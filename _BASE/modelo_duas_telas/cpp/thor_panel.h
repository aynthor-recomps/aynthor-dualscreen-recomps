// Comunicação segura entre a thread do jogo e o painel. C++17, sem dependências.
#pragma once
#include <array>
#include <atomic>
#include <cstddef>
#include <cstdint>
#include <optional>
#include <type_traits>

namespace thor {

// Foto do estado (jogo -> painel). Um escritor e um leitor; nenhum espera o outro.
template <class T>
class Snapshot {
    static_assert(std::is_trivially_copyable_v<T>);

public:
    // Thread do jogo, uma vez por quadro.
    void publish(const T& value) {
        slots_[back_] = value;
        back_ = shared_.exchange(back_ | kFresh, std::memory_order_acq_rel) & kIndex;
    }

    // Thread do painel. Vazio até a primeira publicação.
    std::optional<T> read() {
        if (shared_.load(std::memory_order_relaxed) & kFresh) {
            front_ = shared_.exchange(front_, std::memory_order_acq_rel) & kIndex;
            has_value_ = true;
        }
        if (!has_value_) return std::nullopt;
        return slots_[front_];
    }

private:
    static constexpr uint32_t kIndex = 3, kFresh = 4;
    std::array<T, 3> slots_{};
    uint32_t back_ = 0;               // só o jogo
    std::atomic<uint32_t> shared_{1};
    uint32_t front_ = 2;              // só o painel
    bool has_value_ = false;          // só o painel
};

// Fila de comandos (painel -> jogo). Um escritor e um leitor.
template <class T, size_t N>
class CommandQueue {
    static_assert(std::is_trivially_copyable_v<T>);
    static_assert(N > 0 && (N & (N - 1)) == 0, "N deve ser potência de 2");

public:
    // Thread do painel. Devolve false se a fila estiver cheia.
    bool push(const T& value) {
        const size_t t = tail_.load(std::memory_order_relaxed);
        if (t - head_.load(std::memory_order_acquire) == N) return false;
        items_[t & (N - 1)] = value;
        tail_.store(t + 1, std::memory_order_release);
        return true;
    }

    // Thread do jogo, no início do quadro, até vir vazio.
    std::optional<T> pop() {
        const size_t h = head_.load(std::memory_order_relaxed);
        if (h == tail_.load(std::memory_order_acquire)) return std::nullopt;
        T value = items_[h & (N - 1)];
        head_.store(h + 1, std::memory_order_release);
        return value;
    }

private:
    std::array<T, N> items_{};
    std::atomic<size_t> head_{0}, tail_{0};
};

// Leitura da memória do jogo, com limite conferido.
// Big-endian: GameCube, Wii, Wii U, X360, PS3. Little-endian: PS1, PS2, PSP, GBA, DS, PC.
// N64Recomp guarda a RAM em outra ordem: use as macros MEM_W/MEM_H/MEM_B dele.
class GuestMemory {
public:
    GuestMemory(const uint8_t* base, size_t size, bool big_endian)
        : base_(base), size_(size), big_(big_endian) {}

    std::optional<uint8_t> u8(size_t at) const { return load<1>(at); }
    std::optional<uint16_t> u16(size_t at) const { return load<2>(at); }
    std::optional<uint32_t> u32(size_t at) const { return load<4>(at); }

private:
    template <size_t Bytes>
    std::optional<uint32_t> load(size_t at) const {
        if (Bytes > size_ || at > size_ - Bytes) return std::nullopt;
        uint32_t v = 0;
        for (size_t i = 0; i < Bytes; ++i)
            v |= uint32_t(base_[at + i]) << (8 * (big_ ? Bytes - 1 - i : i));
        return v;
    }
    const uint8_t* base_;
    size_t size_;
    bool big_;
};

}  // namespace thor

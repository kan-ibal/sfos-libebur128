#ifndef EBUR128_SAILFISH_BIT_CAST_COMPAT_HPP
#define EBUR128_SAILFISH_BIT_CAST_COMPAT_HPP

#ifdef __cplusplus
#if __cplusplus >= 202002L
#include <bit>
#if !defined(__cpp_lib_bit_cast) || __cpp_lib_bit_cast < 201806L
#include <cstring>
#include <type_traits>

namespace std {
template <class To, class From>
inline To bit_cast(const From& src) noexcept {
  static_assert(sizeof(To) == sizeof(From),
                "std::bit_cast requires types of equal size");
  static_assert(std::is_trivially_copyable_v<From>,
                "std::bit_cast requires a trivially copyable source type");
  static_assert(std::is_trivially_copyable_v<To>,
                "std::bit_cast requires a trivially copyable destination type");
  To dst;
  std::memcpy(&dst, &src, sizeof(To));
  return dst;
}
}  // namespace std
#endif
#endif
#endif

#endif

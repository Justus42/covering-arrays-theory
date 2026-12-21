#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

// A block is a bit mask on 0,...,q-1. The last point is the opposite anchor.
// Keep one common vertex per orbit. Edges shared by two blocks of the same
// colour are already ruled out by the local pair equations.
struct Signatures {
  using Word = uint64_t;
  struct Event {
    int a, b, kind;
  };
  std::vector<Event> events;
  std::vector<std::vector<Word>> index;
  int count = 0;
  int q;
  std::ofstream out;
  Signatures(int order, std::vector<int> representatives) : q(order) {
    for (int kind = 0; kind < 3; kind++)
      for (int x : representatives)
        for (int a = 1; a < (1 << (q - 1)); a++)
          for (int b = 1; b < a; b++) {
            if ((a & b) != (1 << x))
              continue;
            int i = __builtin_popcount(a), j = __builtin_popcount(b);
            if (i >= 2 && i <= 3 && j >= 2 && j <= 3 && 6 - i - j == kind)
              events.push_back({a, b, kind});
          }
    out.open("q" + std::to_string(q) + ".txt");
    index.resize(events.size());
  }

  // Validate the entire colouring, including the anchor and all missing pairs.
  void add(const std::vector<int> &colour) {
    int n = q - 1;
    for (int x = 0; x < q; x++) {
      int degree[10] = {};
      for (int y = 0; y < q; y++)
        if (x != y) {
          int pair = (1 << x) | (1 << y);
          int seen = 0;
          for (int z = -1; z < q; z++)
            if (z != x && z != y) {
              int c = colour[z < 0 ? pair : pair | (1 << z)];
              assert(c >= 0 && c < n);
              if (z < 0)
                degree[c]++;
              seen |= 1 << c;
            }
          assert(seen == (1 << n) - 1);
        }
      for (int i = 0; i < n; i++)
        assert(q % 2 ? degree[i] == 0 || degree[i] == 2 : degree[i] == 1);
    }
    for (size_t j = 0; j < events.size(); j++) {
      auto [a, b, k] = events[j];
      if (count % 64 == 0)
        index[j].push_back(0);
      if (colour[a] == colour[b])
        index[j].back() |= Word(1) << (count % 64);
    }
    for (int mask = 0; mask < (1 << q); mask++)
      if (__builtin_popcount(mask) == 3)
        out << colour[mask];
    out << "\n";
    assert(out);
    count++;
  }

  void report() {
    std::cout << "q=" << q << " colourings=" << count
              << " events=" << events.size() << "\n";
    // Ordered pairs including diagonal. For each stage OR together
    // all bit sets of partners forbidden by the current colouring.
    long long survivors[3] = {};
    for (int i = 0; i < count; i++) {
      std::vector<Word> forbidden((count + 63) / 64);
      size_t j = 0;
      for (int stage = 0; stage < 3; stage++) {
        while (j < events.size() && events[j].kind == stage) {
          const auto &partners = index[j++];
          if ((partners[i / 64] >> (i % 64)) & 1)
            for (size_t w = 0; w < forbidden.size(); w++)
              forbidden[w] |= partners[w];
        }
        survivors[stage] += count;
        for (Word w : forbidden)
          survivors[stage] -= __builtin_popcountll(w);
      }
    }
    std::cout << "ordered survivors (TT, +TP, +PP):";
    for (auto s : survivors)
      std::cout << " " << s;
    std::cout << "\n";
    assert(survivors[2] == 0);
  }
};

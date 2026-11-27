/* Component profile of a small graph, by exhaustive enumeration of all vertex subsets.
 * For every s = 0..n it prints maxc[s] = max { c(X - S) : |S| = s } (c = number of components; S = V gives 0).
 * Input: edge list "name1 name2" per line (written by `python3 graphs.py --edges X<m> FILE`). At most 40 vertices.
 * Build: cc -O2 -o profile profile.c      Usage: ./profile X3.edges
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n = 0;
static char names[64][32];
static unsigned long long adj[64];
static int id(const char *s) {
  for (int i = 0; i < n; i++) if (!strcmp(names[i], s)) return i;
  if (n == 40) { fprintf(stderr, "too many vertices\n"); exit(2); }
  strcpy(names[n], s); adj[n] = 0; return n++;
}
int main(int argc, char **argv) {
  if (argc != 2) { fprintf(stderr, "usage: %s EDGES\n", argv[0]); return 2; }
  FILE *f = fopen(argv[1], "r");
  if (!f) { perror(argv[1]); return 2; }
  char a[32], b[32];
  while (fscanf(f, "%31s %31s", a, b) == 2) {
    int i = id(a), j = id(b);
    if (i == j) { fprintf(stderr, "loop\n"); return 2; }
    adj[i] |= 1ULL << j; adj[j] |= 1ULL << i;
  }
  int best[65];
  for (int i = 0; i <= n; i++) best[i] = -1;
  unsigned long long full = (1ULL << n) - 1;
  for (unsigned long long S = 0;; S++) {
    unsigned long long R = full & ~S;   /* surviving vertices */
    int c = 0;
    while (R) {                         /* flood one component at a time */
      unsigned long long comp = R & (~R + 1), fr = comp;
      while (fr) {
        int v = __builtin_ctzll(fr); fr &= fr - 1;
        unsigned long long nb = adj[v] & R & ~comp;
        comp |= nb; fr |= nb;
      }
      R &= ~comp; c++;
    }
    int s = __builtin_popcountll(S);
    if (c > best[s]) best[s] = c;
    if (S == full) break;
  }
  printf("n=%d\n", n);
  for (int s = 0; s <= n; s++) printf("s=%d maxc=%d\n", s, best[s]);
  return 0;
}

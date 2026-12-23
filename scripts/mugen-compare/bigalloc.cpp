// LD_PRELOAD: a backtrace for each operator new of 256 KB and more, once per place and size
#include <cstdio>
#include <cstdlib>
#include <execinfo.h>
#include <new>
#include <set>
#include <mutex>
static thread_local int busy; static std::mutex m;
static void note(size_t n){ if(n<256*1024||busy) return; busy=1; void* b[14]; int k=backtrace(b,14); { std::lock_guard<std::mutex> l(m); static std::set<std::pair<size_t,void*>> seen; if(seen.insert({n,k>3?b[3]:0}).second){ fprintf(stderr,"BIG %zu:",n); for(int i=2;i<k;i++) fprintf(stderr," %p",b[i]); fprintf(stderr,"\n"); } } busy=0; }
void* operator new(size_t n){ note(n); void* p=malloc(n?n:1); if(!p) throw std::bad_alloc(); return p; }
void operator delete(void* p) noexcept { free(p); }
void operator delete(void* p,size_t) noexcept { free(p); }

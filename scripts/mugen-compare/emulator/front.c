// A minimal libretro frontend: no screen, software renderer, frames to PPM.
// front CORE GAME SAVEDIR FRAMES EVERY OUTDIR
#include <dlfcn.h>
#include <stdarg.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
struct var { const char *key, *value; };
struct info { const char* path; const void* data; size_t size; const char* meta; };
struct log_cb { void (*log)(int, const char*, ...); };
static const char* save; static const char* out; static int frame, every, fmt; static unsigned W, H;
static void logf_(int level, const char* f, ...) { va_list a; va_start(a, f); if (level >= 1) vfprintf(stderr, f, a); va_end(a); }
static bool env(unsigned cmd, void* data) {
	switch (cmd & 0xffff) {
	case 9: case 31: case 30: *(const char**)data = save; return true;
	case 10: fmt = *(int*)data; return true;
	case 15: { struct var* v = data; v->value = NULL;
		if (strstr(v->key, "graphics_api")) v->value = "Software";
		else if (strstr(v->key, "is_new_3ds")) v->value = "New 3DS";
		else if (strstr(v->key, "disk_shader")) v->value = "disabled";
		return v->value != NULL; }
	case 17: *(bool*)data = false; return true;
	case 27: ((struct log_cb*)data)->log = logf_; return true;
	case 52: *(unsigned*)data = 2; return true;
	case 74: *(bool*)data = true; return true;
	case 7: printf("shutdown asked at frame %d\n", frame); return true;
	case 3: *(bool*)data = true; return true;
	case 67: case 68: case 53: case 54: case 55: case 16: case 11: case 35: case 36: case 37: case 32: case 44: return true;
	}
	return false;
}
static void video(const void* d, unsigned w, unsigned h, size_t pitch) {
	W = w; H = h;
	if (!d || d == (void*)-1 || !every || frame % every) return;
	char name[600]; snprintf(name, sizeof name, "%s/%06d.ppm", out, frame); FILE* f = fopen(name, "wb"); if (!f) return;
	fprintf(f, "P6\n%u %u\n255\n", w, h);
	for (unsigned y = 0; y < h; y++) for (unsigned x = 0; x < w; x++) {
		uint8_t c[3];
		if (fmt == 1) { uint32_t p = ((const uint32_t*)((const char*)d + y * pitch))[x]; c[0] = p >> 16; c[1] = p >> 8; c[2] = p; }
		else { uint16_t p = ((const uint16_t*)((const char*)d + y * pitch))[x]; c[0] = (p >> 11) << 3; c[1] = ((p >> 5) & 63) << 2; c[2] = (p & 31) << 3; }
		fwrite(c, 1, 3, f);
	}
	fclose(f);
}
static void audio(int16_t l, int16_t r) { (void)l; (void)r; }
static size_t batch(const int16_t* d, size_t n) { (void)d; return n; }
static void poll(void) {}
static int16_t input(unsigned p, unsigned dev, unsigned i, unsigned id) { (void)p; (void)dev; (void)i; (void)id; return 0; }
int main(int c, char** v) {
	void* so = dlopen(v[1], RTLD_NOW); if (!so) { puts(dlerror()); return 1; }
	save = v[3]; int frames = atoi(v[4]); every = atoi(v[5]); out = v[6];
#define F(n, T) __typeof__(T) n = (__typeof__(T))dlsym(so, "retro_" #n)
	F(set_environment, void (*)(void*)); F(set_video_refresh, void (*)(void*)); F(set_audio_sample, void (*)(void*)); F(set_audio_sample_batch, void (*)(void*));
	F(set_input_poll, void (*)(void*)); F(set_input_state, void (*)(void*)); F(init, void (*)(void)); F(load_game, bool (*)(struct info*)); F(run, void (*)(void)); F(unload_game, void (*)(void)); F(deinit, void (*)(void));
	set_environment(env); set_video_refresh(video); set_audio_sample(audio); set_audio_sample_batch(batch); set_input_poll(poll); set_input_state(input);
	init();
	struct info g = { v[2], 0, 0, 0 };
	if (!load_game(&g)) { puts("load failed"); return 1; }
	time_t t0 = time(NULL);
	for (frame = 1; frame <= frames; frame++) { run(); if (frame % 100 == 0) { printf("frame %d, %ld s, %ux%u\n", frame, (long)(time(NULL) - t0), W, H); fflush(stdout); } }
	puts("done"); fflush(stdout); _Exit(0);
}

// false_sharing.c - microbenchmark de falso compartido para E5.
//
// Uso: false_sharing <hilos> <pad|nopad> <iteraciones>
//
// El hilo principal trabaja como tid 0, de modo que el número total de hilos
// es igual a <hilos>. Así coincide con el número de núcleos simulados (-n) en
// gem5 modo SE, donde cada hilo necesita su propio contexto de CPU.

#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>

#ifdef USE_M5
#include <gem5/m5ops.h>
#endif

typedef struct {
    volatile uint64_t val;
    char pad[56];
} __attribute__((aligned(64))) padded_counter_t;

static volatile uint64_t *nopad_counters = NULL;
static padded_counter_t  *pad_counters   = NULL;

static int num_threads = 4;
static int use_pad     = 0;
static uint64_t iters  = 200000ULL;

static pthread_barrier_t bar_start;
static pthread_barrier_t bar_end;

static void *worker(void *arg) {
    int tid = (int)(intptr_t)arg;
    pthread_barrier_wait(&bar_start);
    if (use_pad) {
        for (uint64_t i = 0; i < iters; i++) pad_counters[tid].val++;
    } else {
        for (uint64_t i = 0; i < iters; i++) nopad_counters[tid]++;
    }
    pthread_barrier_wait(&bar_end);
    return NULL;
}

int main(int argc, char **argv) {
    if (argc >= 2) num_threads = atoi(argv[1]);
    if (argc >= 3 && strcmp(argv[2], "pad") == 0) use_pad = 1;
    if (argc >= 4) iters = strtoull(argv[3], NULL, 10);
    if (num_threads < 1) num_threads = 1;

    if (use_pad) {
        if (posix_memalign((void **)&pad_counters, 64,
                           (size_t)num_threads * sizeof(padded_counter_t)) != 0) return 1;
        memset(pad_counters, 0, (size_t)num_threads * sizeof(padded_counter_t));
    } else {
        if (posix_memalign((void **)&nopad_counters, 64,
                           (size_t)num_threads * sizeof(uint64_t)) != 0) return 1;
        memset((void *)nopad_counters, 0, (size_t)num_threads * sizeof(uint64_t));
    }

    // Participan exactamente num_threads hilos: el principal (tid 0) + num_threads-1.
    pthread_barrier_init(&bar_start, NULL, (unsigned)num_threads);
    pthread_barrier_init(&bar_end,   NULL, (unsigned)num_threads);

    pthread_t *threads = malloc((size_t)num_threads * sizeof(pthread_t));
    if (threads == NULL) return 1;

    for (int t = 1; t < num_threads; t++) {
        if (pthread_create(&threads[t], NULL, worker, (void *)(intptr_t)t) != 0) {
            fprintf(stderr, "false_sharing: pthread_create falló (t=%d). "
                            "¿Hay al menos %d núcleos simulados?\n", t, num_threads);
            return 1;
        }
    }

#ifdef USE_M5
    m5_reset_stats(0, 0);              // inicio ROI
#endif
    worker((void *)(intptr_t)0);       // el principal trabaja como tid 0 (incluye ambas barreras)
#ifdef USE_M5
    m5_dump_stats(0, 0);               // fin ROI
#endif

    for (int t = 1; t < num_threads; t++) pthread_join(threads[t], NULL);

    uint64_t total = 0;
    for (int t = 0; t < num_threads; t++)
        total += use_pad ? pad_counters[t].val : nopad_counters[t];

    uint64_t expected = (uint64_t)num_threads * iters;
    printf("false_sharing T=%d mode=%s iters=%lu total=%lu %s\n",
           num_threads, use_pad ? "pad" : "nopad",
           (unsigned long)iters, (unsigned long)total,
           (total == expected) ? "OK" : "FAIL");

    pthread_barrier_destroy(&bar_start);
    pthread_barrier_destroy(&bar_end);
    free(threads);
    free(use_pad ? (void *)pad_counters : (void *)nopad_counters);
    return (total == expected) ? 0 : 1;
}

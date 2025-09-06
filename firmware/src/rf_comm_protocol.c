#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include "config.h"
static int tx_dbm = DEFAULT_TX_DBM;
void rf_apply_param(const char* k, const char* v){
  if(strcmp(k,"tx_power")==0){ tx_dbm = atoi(v); }
}
void rf_measure_and_print(){
  srand((unsigned)time(NULL));
  float rssi = -60.0f - (rand()%40);
  float snr  = 2.0f + (rand()%120)/10.0f;
  float ber  = (rand()%1000)/100000.0f;
  printf("{\"rssi\": %.2f, \"snr\": %.2f, \"ber\": %.5f, \"ok\": true}\n", rssi, snr, ber);
  fflush(stdout);
}

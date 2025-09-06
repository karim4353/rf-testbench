#include <stdio.h>
#include <string.h>
#include "config.h"
void rf_apply_param(const char* k, const char* v);
void rf_measure_and_print();
static void uart_write(const char* s){ printf("%s", s); fflush(stdout); }
static int uart_read_line(char* b,int n){ if(fgets(b,n,stdin)==NULL) return 0; return (int)strlen(b); }
int main(void){
  uart_write("READY\n");
  char line[256];
  while(1){
    int m = uart_read_line(line, sizeof(line));
    if(m<=0) continue;
    if(strncmp(line,"PING",4)==0){ uart_write("PONG\n"); }
    else if(strncmp(line,"MEASURE",7)==0){ rf_measure_and_print(); }
    else if(strncmp(line,"SET ",4)==0){
      char* eq = strchr(line+4,'=');
      if(!eq){ uart_write("ERR\n"); continue; }
      *eq = 0; const char* k=line+4; const char* v=eq+1;
      char* nl = strchr((char*)v,'\n'); if(nl) *nl=0;
      rf_apply_param(k,v); uart_write("OK\n");
    } else { uart_write("ERR\n"); }
  }
}

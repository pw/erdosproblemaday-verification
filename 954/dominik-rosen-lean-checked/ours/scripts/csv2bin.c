/* read "index,value" CSV on stdin (header line first), check index = row, values strictly increasing; write uint64 values */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){ FILE*o=fopen(argv[1],"wb"); char line[256]; if(!fgets(line,256,stdin))return 2;
  unsigned long long idx,val,prev=0,row=0;
  while(fgets(line,256,stdin)){ if(sscanf(line,"%llu,%llu",&idx,&val)!=2){fprintf(stderr,"bad line %llu\n",row);return 2;}
    row++; if(idx!=row){fprintf(stderr,"index mismatch at %llu\n",row);return 2;} if(val<=prev){fprintf(stderr,"not increasing at %llu\n",row);return 2;}
    uint64_t v=val; fwrite(&v,8,1,o); prev=val; }
  fclose(o); fprintf(stderr,"rows=%llu last=%llu\n",row,prev); return 0; }

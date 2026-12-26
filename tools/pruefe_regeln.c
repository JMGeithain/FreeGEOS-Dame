/* Prueft die Spielregeln und den Computergegner von Dame auf dem PC:
 * zaehlt alle Zugfolgen ab der Grundstellung (mit Schlagzwang bekannt:
 * 7, 49, 302, 1469, 7361, 36768, 179740, 845931) und laesst die Staerken
 * gegeneinander spielen.
 *     gcc -O2 -w tools/pruefe_regeln.c -o pruefe && ./pruefe
 * SPDX-License-Identifier: Apache-2.0, 2026 (c) Johannes Moeller, Syhra */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>
#include <stdint.h>
typedef uint8_t byte; typedef int8_t sbyte; typedef uint16_t word; typedef int16_t sword; typedef uint32_t dword; typedef int32_t sdword; typedef int Boolean;
#define TRUE 1
#define FALSE 0
static unsigned long total; static dword TimerGetCount(void){return clock()/(CLOCKS_PER_SEC/60);}
#include "../Dame/dmregel.goh"
static void StartBoard(byte*bd){for(int q=0;q<32;q++)bd[q]=q<12?RED:q>=20?WHITE:EMPTY;}
static unsigned long perft(byte*bd,byte side,byte rules,int d){ Move l[128]; Gen g; memcpy(g.bd,bd,32); g.rules=rules; g.list=l; g.max=128; GenMoves(&g,side); if(memcmp(g.bd,bd,32))abort(); if(d==1){return g.num;} unsigned long n=0; for(int i=0;i<g.num;i++){byte b[32];memcpy(b,bd,32);DoMove(b,&l[i]);n+=perft(b,OTHER(side),rules,d-1);} return n;}
int play(int a,int b,byte rules){ byte bd[32]; StartBoard(bd); byte s=WHITE; Job j; Move m; int quiet=0; for(int p=0;p<300;p++){ j.id=sWantId=1; memcpy(j.bd,bd,32); j.side=s;j.rules=rules;j.level=s==WHITE?a:b; if(!Think(&j,&m)) return s==WHITE?-1:1; quiet=(m.n||!(bd[m.from]&KING))?0:quiet+1; DoMove(bd,&m); total+=aiNodes; if(quiet>40)return 0; s=OTHER(s);} return 0;}
int main(){ InitBoard(); byte bd[32]; StartBoard(bd); byte R[]={R_MUST,R_MUST|R_FLY,R_FLY,0};
 for(int r=0;r<4;r++){printf("rules %d:",R[r]);for(int d=1;d<=8;d++)printf(" %lu",perft(bd,WHITE,R[r],d));puts("");}
 aiPool=malloc(NUM_POOL*sizeof(Move)); printf("Move %zu\n",sizeof(Move)); sSeed=99;
 int prs[][2]={{1,0},{2,1},{3,2},{3,1}}; for(int k=0;k<4;k++){int w=0,l=0,d=0;for(int g=0;g<10;g++){int x=g&1?-play(prs[k][1],prs[k][0],R[1]):play(prs[k][0],prs[k][1],R[1]); x>0?w++:x<0?l++:d++;} printf("Stufe %d gegen %d: %d gewonnen, %d verloren, %d remis\n",prs[k][0],prs[k][1],w,l,d);}
 StartBoard(bd); Job j; j.id=sWantId=1;memcpy(j.bd,bd,32);j.side=WHITE;j.rules=R[1]; j.level=3; Move m; Think(&j,&m); printf("Tiefe 7 Start: Knoten(mod 65536) %u\n",aiNodes);
}

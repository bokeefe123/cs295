#include <cstdlib>
#include <stdint.h>
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <math.h>

typedef enum CTYPE_T {
  PUSH,
  POP,
  ADD,
  SUB,
  MULT,
  DUP,
  END
} ctype_t;

typedef struct COMMAND_T {
  ctype_t typ;
  uint8_t arg;

} command_t;

FILE * LOGFILE;


void open_log(){
  const char * LOGFILE_NAME = "cmds.txt";
  LOGFILE = fopen(LOGFILE_NAME, "w");
}


void close_log(FILE * LOGFILE){
  if(LOGFILE != NULL){
    fclose(LOGFILE);
  }
}

#define MAX_SIZE 24

int interpret(const command_t* cmds, size_t n_cmds){
  int stack[MAX_SIZE];
  int index = 0;
  int tmp;

  bool has_error = false;
  open_log();

  fprintf(LOGFILE,"#cmds=%zu, size=%lu\n", n_cmds, sizeof(command_t));
  for(int i=0; i < n_cmds; i+= 1){
    if(has_error){
      break;
    }
    switch(cmds[i].typ){
    case PUSH:
      stack[index] = cmds[i].arg;
      index += 1;
      fprintf(LOGFILE,"push %d;", cmds[i].arg);
      break;
    case DUP:
      stack[index] = stack[index-1];
      index += 1;
      fprintf(LOGFILE,"dup;");
      break;
    case POP:
      index = index > 0 ? index -1 : 0;
      fprintf(LOGFILE,"pop;");
      break;
    case SUB:
      tmp = cmds[i].arg - stack[index];
      fprintf(LOGFILE,"sub;");
      stack[index] = tmp;
      break;
    case ADD:
      tmp = cmds[i].arg + stack[index];
      fprintf(LOGFILE,"add;");
      stack[index] = tmp;
      break;
    case MULT:
      tmp = cmds[i].arg*stack[index];
      fprintf(LOGFILE, "mult;");
      stack[index] = tmp;
      break;
    default:
      continue;
    }
    }
  fprintf(LOGFILE,"\n");
  close_log(LOGFILE);
  return stack[index];
}


extern "C" int LLVMFuzzerTestOneInput(const uint8_t *Data, size_t Size){
  int n_cmds = Size/sizeof(command_t);
  interpret(reinterpret_cast<const command_t *>(Data), n_cmds);
  return 0;

}


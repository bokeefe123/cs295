#include <cstdlib>
#include <stdint.h>
#include <assert.h>
#include <string.h>
#include <stdio.h>

int test_function(const char * c,  size_t n){
  const char * KEY = "hi!";
  if(n != strlen(KEY)){
    return 0;
  }
  for(int i=0; i < n; i++){
    if(c[i] != KEY[i]){
	return 0;
    }
  }
  printf("string: %s\n", c);
  assert(false);
}


extern "C" int LLVMFuzzerTestOneInput(const uint8_t *Data, size_t Size){
  //test_function2(reinterpret_cast<const char*>(Data), Size);
	  test_function(reinterpret_cast<const char*>(Data), Size);
		return 0;

}

/*
int main(){
	test_function("hello", 6);
}
*/


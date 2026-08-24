def read_file_line_by_line(filename):
    with open(filename,"r")as file:
        for line in file:
            yield line.strip()
class Timer:

    def__enter__(self):
    self.start_time=time.time()
    print("Exceution start...")
    return self
def __ exit__(self,exe_type,exc_value,traceback):
end_time=time.time()
execution_time=end_time-self.start_time
print("Execution completed.")
print("Execution time:",execution_time",seconds")
#Using Generator and Context manger
with Timer():
    for line in
   read_file_line_by_line("largefile.txt"):
print(line) 
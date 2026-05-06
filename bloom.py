import mmh3

class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def _getHash(self, item, seed):
        return mmh3.hash(item, seed, signed= False) % self.size
    
    def _get_num_hashes_hash(self,item):
        hash_return = []
        for i in range(self.num_hashes):
            hash_return.append(self._getHash(item,i))
        return hash_return

    def check(self,item):
        hash_list = self._get_num_hashes_hash(item)
        flage = False
        for i in range(self.num_hashes):
            if(self.bit_array[hash_list[i]] == 0):
                flage = True
        if(flage):
            for i in range(self.num_hashes):
                self.bit_array[hash_list[i]] = 1
            return flage
        else:
            return flage

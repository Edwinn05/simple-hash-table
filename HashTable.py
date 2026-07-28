import os
import json


class HashTable:
    def __init__(self,size = 1024):
        self.collection = {}
        self.size = size
    def hash(self,key: str):
        if not isinstance(key,str):
            raise TypeError(f'{key} should be a string')
        hash_value = 0
        prime = 31
        for i,char in enumerate(key):
            hash_value += ord(char) * (prime ** i)
        return hash_value % self.size
    def add(self,key,value):
        hashed = self.hash(key)
        if hashed not in self.collection:
            self.collection[hashed] = []
        self.collection[hashed].append((key,value))
    def remove(self,key):
        hashed = self.hash(key)
        if hashed in self.collection:
            self.collection[hashed] = [(k,v) for k,v in self.collection[hashed] if k != key]
            if not  self.collection[hashed]:
                del self.collection[hashed]
    def lookup(self,key):
        hashed = self.hash(key)
        if hashed in self.collection:
            for k,v in self.collection[hashed]:
                if k == key:
                    return v
        return None


instance1 = HashTable()
instance1.add('golf','sport')
instance1.add('boxing','sport')
print(instance1.hash('boxing'))
print(instance1.lookup('golf'))
print(instance1.lookup('golf'))
print(instance1.collection)
with open("collective.json", "w") as f:
    json.dump(instance1.collection, f, indent=4) 
print(os.path.abspath('collective.json'))
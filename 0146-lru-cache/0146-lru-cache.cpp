
#include <unordered_map>
#include <list>
using namespace std;

class LRUCache {
private:
    int capacity_;
    list<pair<int, int>> lru_list_;
    unordered_map<int, list<pair<int, int>>::iterator> cache_;
public:
    LRUCache(int capacity) {
        capacity_ = capacity;
    }

    int get(int key) {
        auto it = cache_.find(key);

        if (it == cache_.end()) {
            return -1;
        }
        lru_list_.splice(lru_list_.begin(), lru_list_, it->second);
        return it->second->second;
    }
    void put(int key, int value) {

        auto it = cache_.find(key);
        if (it != cache_.end()) {
            it->second->second = value;
            lru_list_.splice(lru_list_.begin(), lru_list_, it->second);
            return;
        }
        if (cache_.size() == capacity_) {
            int lru_key = lru_list_.back().first;

            lru_list_.pop_back();
            cache_.erase(lru_key);
        }
        lru_list_.emplace_front(key, value);

        cache_[key] = lru_list_.begin();
    }
};


/**
 * Your LRUCache object will be instantiated and called as such:
 * LRUCache* obj = new LRUCache(capacity);
 * int param_1 = obj->get(key);
 * obj->put(key,value);
 */
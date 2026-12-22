from word import Word
from enum import Enum
import json
from dataclasses import asdict, dataclass, field
from dataclasses_json import DataClassJsonMixin
import logging
from datetime import datetime
import random

@dataclass
class WordBook(DataClassJsonMixin):
    dataDir: str
    words: dict[str,Word] = field(default_factory=dict)

    def load_words(self) -> None:
        try:
            with open(self.dataDir,'r') as file:
                loaded = WordBook.from_json(file.read())
            self.words = loaded.words
        except BaseException as e:
            logging.error(e,'Something Wrong while load words from disk')
            raise e
    def sink_words(self):
        try:
            with open(self.dataDir,'w') as file:
                file.write(self.to_json(ensure_ascii=False))
        except BaseException as e:
            logging.error(e,'Something Wrong while sink words')
            raise e
        
            
    def add_word(self,word,meaning):
        self.load_words()
        word_lower = word.lower()
        if word_lower in self.words:
            print(f'{word_lower} has exsit!')
        self.words[word_lower] = Word(word_lower,meaning,datetime.now())
        self.sink_words()

    def delete_word(self,word):
        self.load_words()
        self.words.pop(word,'Success')
        self.sink_words()

    def stats(self):
        self.load_words()
        alpha_table: dict[str,int] = {}
        count = len(self.words)
        print(f'you have stored {count} words\n')
        for word in self.words:
            if word[0] in alpha_table:
                alpha_table[word[0]] += 1
            else:
                alpha_table[word[0]] = 1
        for k,v in alpha_table.items():
            print(f'The words begin With {k}\'s count {v}')
        recent_add_words = sorted(self.words.values(),key=lambda word:word.created_time,reverse=True)
        print('Last recent 5 words:\n')
        num = min(5,len(recent_add_words))
        for i in range(num):
            print(recent_add_words[i].word)
        
    def search(self,word:str):
        self.load_words()
        for k,v in self.words.items():
            if word.lower() in k.lower() or word.lower() in v.meaning.lower():
                print(f'Found {k}: {v.meaning}')
        print('Not found')

    def list_words(self,limit: int):
        self.load_words()
        words = list(sorted(self.words.values(),key=lambda x:x.word))
        n = min(limit,len(self.words))
        for i in range(n):
            print(f'{words[i].word}:{words[i].meaning}')

    def review_words(self,count: int):
        self.load_words()
        words_list = list(self.words.values())
        for i in range(count):
            ran = random.randrange(len(words_list))
            word = words_list[ran]
            print(words_list[ran].word,'\n')
            str = input(f'{word.word}的释义是:\n').strip()
            if str == word.meaning:
                print('答对了\n')
            else:
                print('答错了\n')

    def export_words(self,format: 'ExportFormat',output: str):
        self.load_words()
        with open(output,'w') as file:
            if format == ExportFormat.JSON:
                file.write(self.to_json())
            else:
                pass

class ExportFormat(Enum):
    CSV = 'csv'
    JSON = 'json'

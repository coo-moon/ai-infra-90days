import os
from argparser import WordbookArgParser
from pathlib import Path
from wordBook import WordBook
from wordBook import ExportFormat

if __name__ == '__main__':
    cwd = Path(os.getcwd())
    ap = WordbookArgParser()
    args = ap.parse_args()
    wordBook = WordBook(args.data)
    
    match args.command:
        case 'add':
            wordBook.add_word(args.word,args.meaning)
        case 'list':
            wordBook.list_words(args.limit)
        case 'search':
            wordBook.search(args.word)
        case 'review':
            wordBook.review_words(args.count)
        case 'delete':
            wordBook.delete_word(args.word)
        case 'stats':
            wordBook.stats()
        case 'export':
            wordBook.export_words(ExportFormat(args.format),args.output)




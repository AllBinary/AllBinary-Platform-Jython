# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.string

from __future__ import absolute_import, division, print_function, unicode_literals



class StringMaker(object):

    def _init_fields(self):
        if "charArray" not in vars(self): self.charArray = None
        if "currentLength" not in vars(self): self.currentLength = 0
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        StringMaker._init_fields(self)
        self.charArray = ['\0'] * (20)
    

    def append(self, string):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if string is None: string = "null"
        stringLength = len(string)
        self.ensureCapacity(self.currentLength + stringLength)
        self.charArray[self.currentLength:self.currentLength + (stringLength - 0)] = list(string[0:stringLength])
                    
        self.currentLength += stringLength
        return self
    

    def appendchar(self, c):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity(self.currentLength + 1)
        self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = c
        return self
    

    def appendCharArray(self, charArray, start, end):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity(self.currentLength + (end - start))
        for index in range(start, end):
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = charArray[index]
        return self
    

    def appendbyte(self, b):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(b))
        return self
    

    def appendshort(self, b):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(b))
        return self
    

    def appendint(self, i):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(i))
        return self
    

    def appendlong(self, l):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(l))
        return self
    

    def appendfloat(self, f):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(f))
        return self
    

    def appendboolean(self, bool):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if bool:
            self.ensureCapacity(self.currentLength + 4)
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 't'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'r'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'u'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'e'
        else:
            self.ensureCapacity(self.currentLength + 5)
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'f'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'a'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'l'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 's'
            self.charArray[((setattr(self, "currentLength", self.currentLength + 1) or self.currentLength) - 1)] = 'e'
        return self
    

    def ensureCapacity(self, minSize):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.charArray)
        if minSize > oldCapacity:
            newCapacity = oldCapacity * 3
            if newCapacity < minSize:
                newCapacity = minSize
            copy = ['\0'] * (newCapacity)
            min = self.min(len(self.charArray), newCapacity)
            __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.charArray, 0, copy, 0, min)
            self.charArray = copy
    

    def min(self, value, value2):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return (value if (value <= value2) else value2)
    

    def delete(self, start, end):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.currentLength -= (end - start)
        return self
    

    def length(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.currentLength
    

    def toString(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return "".join(self.charArray[0:0 + self.currentLength])

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor



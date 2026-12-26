# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.string

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class StringMaker(object):

    def _init_fields(self):
        if "charArray" not in vars(self): self.charArray = None
        if "currentLength" not in vars(self): self.currentLength = 0
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        StringMaker._init_fields(self)
        self.charArray = ['\0'] * (20)
    

    @java_hints(string="str")
    def append(self, string):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if string is None: string = "null"
        stringLength = len(string)
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentLength + stringLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.charArray[self.currentLength:self.currentLength + (stringLength - 0)] = list(string[0:stringLength])
                    
        self.currentLength = (_jw if [_jw for _jw in (self.currentLength + stringLength,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return self
    

    @java_hints(c="str")
    def appendchar(self, c):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentLength + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = c
        return self
    

    @java_hints(charArray="list[str]", start="int", end="int")
    def appendCharArray(self, charArray, start, end):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentLength + (end - start),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        for index in range(start, end):
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = charArray[index]
        return self
    

    @java_hints(b="int")
    def appendbyte(self, b):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(java_str(b))
        return self
    

    @java_hints(b="int")
    def appendshort(self, b):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(java_str(b))
        return self
    

    @java_hints(i="int")
    def appendint(self, i):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(java_str(i))
        return self
    

    @java_hints(l="long")
    def appendlong(self, l):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(unicode(l))
        return self
    

    @java_hints(f="float")
    def appendfloat(self, f):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.append(java_float_str(f))
        return self
    

    @java_hints(bool="bool")
    def appendboolean(self, bool):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if bool:
            self.ensureCapacity((_jw if [_jw for _jw in (self.currentLength + 4,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 't'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'r'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'u'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'e'
        else:
            self.ensureCapacity((_jw if [_jw for _jw in (self.currentLength + 5,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'f'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'a'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'l'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 's'
            self.charArray[(setattr(self, "currentLength", _jo1 + 1 if [_jo1 for _jo1 in (self.currentLength,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = 'e'
        return self
    

    @java_hints(minSize="int")
    def ensureCapacity(self, minSize):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.charArray)
        if minSize > oldCapacity:
            newCapacity = (_jw if [_jw for _jw in (oldCapacity * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if newCapacity < minSize:
                newCapacity = minSize
            copy = ['\0'] * (newCapacity)
            min = self.min(len(self.charArray), newCapacity)
            __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.charArray, 0, copy, 0, min)
            self.charArray = copy
    

    @java_hints(value="int", value2="int")
    def min(self, value, value2):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return (value if (value <= value2) else value2)
    

    @java_hints(start="int", end="int")
    def delete(self, start, end):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.currentLength = (_jw if [_jw for _jw in (self.currentLength - (end - start),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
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



# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


#This is a very fast and simple resizable list.
class BasicArrayList(object):
    SIZE = ", Size: "

    def _init_fields(self):
        self.arrayUtil = ArrayUtil.getInstance()
        if "objectArray" not in vars(self): self.objectArray = None
        self.currentIndex = 0
    

    @java_hints(objectArray="list[object]")
    def __init__(self, objectArray):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        BasicArrayList._init_fields(self)
        self.objectArray = objectArray
    

    @java_hints(index="int", element="object")
    def addAt(self, index, element):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if index > self.currentIndex or index < 0:
            stringBuffer = StringMaker()
            stringBuffer.append(CommonLabels.getInstance().INDEX_LABEL)
            stringBuffer.appendint(index)
            stringBuffer.append(BasicArrayList.SIZE)
            stringBuffer.appendint(self.currentIndex)
            raise IndexError(unicode(stringBuffer))
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, index, self.objectArray, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (self.currentIndex - index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.objectArray[index] = element
        self.currentIndex = self.currentIndex + 1 if self.currentIndex != 2147483647 else -2147483648
    

    @java_hints(anyType="object")
    def add(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.objectArray[(setattr(self, "currentIndex", _jo1 + 1 if [_jo1 for _jo1 in (self.currentIndex,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = anyType
        return True
    

    @java_hints(index="int")
    def removeAt(self, index):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if index >= self.currentIndex:
            stringBuffer = StringMaker()
            stringBuffer.append(CommonLabels.getInstance().INDEX_LABEL)
            stringBuffer.appendint(index)
            stringBuffer.append(BasicArrayList.SIZE)
            stringBuffer.appendint(self.currentIndex)
            raise IndexError(unicode(stringBuffer))
        oldValue = self.objectArray[index]
        numMoved = (_jw if [_jw for _jw in (self.currentIndex - index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if numMoved > 0:
            __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.objectArray, index, numMoved)
        self.objectArray[(setattr(self, "currentIndex", [_jv1 for _jv1 in (self.currentIndex - 1 if self.currentIndex > -1073741823 else (self.currentIndex - 1 if self.currentIndex != -2147483648 else 2147483647),)][0]) or _jv1)] = None
        return oldValue
    

    @java_hints(anyType="object")
    def remove(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is None:
            index = 0
            while index < self.currentIndex:
                if self.objectArray[index] is None:
                    numMoved = (_jw if [_jw for _jw in (self.currentIndex - index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    if numMoved > 0:
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.objectArray, index, numMoved)
                    self.objectArray[(setattr(self, "currentIndex", [_jv1 for _jv1 in (self.currentIndex - 1 if self.currentIndex > -1073741823 else (self.currentIndex - 1 if self.currentIndex != -2147483648 else 2147483647),)][0]) or _jv1)] = None
                    return True
                index += 1
        else:
            index = 0
            while index < self.currentIndex:
                if anyType is self.objectArray[index] or java_equals(anyType, self.objectArray[index]):
                    numMoved = (_jw if [_jw for _jw in (self.currentIndex - index - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    if numMoved > 0:
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.objectArray, index, numMoved)
                    self.objectArray[(setattr(self, "currentIndex", [_jv1 for _jv1 in (self.currentIndex - 1 if self.currentIndex > -1073741823 else (self.currentIndex - 1 if self.currentIndex != -2147483648 else 2147483647),)][0]) or _jv1)] = None
                    return True
                index += 1
        return False
    

    @java_hints(list_="BasicArrayList")
    def removeAll2(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        result = True
        size = list_.size()
        for index in range(0, size):
            if self.remove(list_.get(index)):
                pass
            else:
                result = False
        return result
    

    @java_hints(list_="BasicArrayList")
    def addAll2(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentIndex + list_.currentIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        listSize = list_.currentIndex
        for index in range(0, listSize):
            self.objectArray[(setattr(self, "currentIndex", _jo1 + 1 if [_jo1 for _jo1 in (self.currentIndex,)][0] < 1073741823 else (_jo1 + 1 if _jo1 != 2147483647 else -2147483648)) or _jo1)] = list_.objectArray[index]
        return True
    

    @java_hints(list_="BasicArrayList")
    def addAllList(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        newObjectArray = list_.toArray()
        return self.addAll(newObjectArray)
    

    @java_hints(newObjectArray="list[object]")
    def addAll(self, newObjectArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        numSize = len(newObjectArray)
        self.ensureCapacity((_jw if [_jw for _jw in (self.currentIndex + numSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(newObjectArray, 0, self.objectArray, self.currentIndex, numSize)
        self.currentIndex = (_jw if [_jw for _jw in (self.currentIndex + numSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return numSize != 0
    

    @java_hints(minSize="int")
    def ensureCapacity(self, minSize):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.objectArray)
        if minSize > oldCapacity:
            newCapacity = (_jw if [_jw for _jw in ((int(((_jw if [_jw for _jw in (oldCapacity * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(1) & 31)) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if newCapacity < minSize:
                newCapacity = minSize
            self.objectArray = self.arrayUtil.copyOf(self.objectArray, newCapacity)
    

    def trimToSize(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.objectArray)
        if self.currentIndex < oldCapacity:
            self.objectArray = self.arrayUtil.copyOf(self.objectArray, self.currentIndex)
    

    @java_hints(anyType="object")
    def indexOf(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is None:
            for i in range(0, self.currentIndex):
                if self.objectArray[i] is None:
                    return i
        else:
            for i in range(0, self.currentIndex):
                if java_equals(anyType, self.objectArray[i]):
                    return i
        return -1
    

    @java_hints(anyType="object")
    def lastIndexOf(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is None:
            for i in range((_jw if [_jw for _jw in (self.currentIndex - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                if self.objectArray[i] is None:
                    return i
        else:
            for i in range((_jw if [_jw for _jw in (self.currentIndex - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                if java_equals(anyType, self.objectArray[i]):
                    return i
        return -1
    

    @java_hints(index="int")
    def get(self, index):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if index >= self.currentIndex:
            stringBuffer = StringMaker()
            stringBuffer.append(CommonLabels.getInstance().INDEX_LABEL)
            stringBuffer.appendint(index)
            stringBuffer.append(BasicArrayList.SIZE)
            stringBuffer.appendint(self.currentIndex)
            raise IndexError(unicode(stringBuffer))
        return self.objectArray[index]
    

    @java_hints(index="int", element="object")
    def set(self, index, element):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if index >= self.currentIndex:
            stringBuffer = StringMaker()
            stringBuffer.append(CommonLabels.getInstance().INDEX_LABEL)
            stringBuffer.appendint(index)
            stringBuffer.append(BasicArrayList.SIZE)
            stringBuffer.appendint(self.currentIndex)
            raise IndexError(unicode(stringBuffer))
        oldValue = self.objectArray[index]
        self.objectArray[index] = element
        return oldValue
    

    def clear(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        for i in range(0, self.currentIndex):
            self.objectArray[i] = None
        self.currentIndex = 0
    

    def size(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.currentIndex
    

    def isEmpty(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.currentIndex == 0
    

    @java_hints(anyType="object")
    def contains(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.indexOf(anyType) >= 0
    

    def toArray(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.arrayUtil.copyOf(self.objectArray, self.currentIndex)
    

    @java_hints(objectArray="list[object]")
    def toArrayType(self, objectArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if len(objectArray) < self.currentIndex:
            return self.arrayUtil.copyOfType(self.objectArray, self.currentIndex, type(objectArray))
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, 0, objectArray, 0, self.currentIndex)
        if len(objectArray) > self.currentIndex:
            objectArray[self.currentIndex] = None
        return objectArray
    

    def clone(self):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        from ab.jsinterop.annotations.JsMethod import JsMethod
        size = self.size()
        list_ = BasicArrayListS(size)
        anyType = None
        for index in range(0, size):
            anyType = self.objectArray[index]
            list_.add(anyType)
        return list_
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        COMMA_SEP = CommonSeps.getInstance().COMMA_SEP
        stringBuffer = StringMaker()
        for index in range(0, self.currentIndex):
            stringBuffer.append(unicode(self.objectArray[index]))
            stringBuffer.append(COMMA_SEP)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty
from ab.org.allbinary.util.ArrayUtil import ArrayUtil



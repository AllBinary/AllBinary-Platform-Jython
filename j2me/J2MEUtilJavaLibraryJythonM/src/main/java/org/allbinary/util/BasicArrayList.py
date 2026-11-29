# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_equals


#This is a very fast and simple resizable list.
class BasicArrayList(object):
    SIZE = ", Size: "

    def _init_fields(self):
        self.arrayUtil = ArrayUtil.getInstance()
        if "objectArray" not in vars(self): self.objectArray = None
        self.currentIndex = 0
    

    def __init__(self, objectArray):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        BasicArrayList._init_fields(self)
        self.objectArray = objectArray
    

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
        self.ensureCapacity(self.currentIndex + 1)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, index, self.objectArray, index + 1, self.currentIndex - index)
        self.objectArray[index] = element
        self.currentIndex += 1
    

    def add(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity(self.currentIndex + 1)
        self.objectArray[((setattr(self, "currentIndex", self.currentIndex + 1) or self.currentIndex) - 1)] = anyType
        return True
    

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
        numMoved = self.currentIndex - index - 1
        if numMoved > 0:
            __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, index + 1, self.objectArray, index, numMoved)
        self.objectArray[(setattr(self, "currentIndex", self.currentIndex - 1) or self.currentIndex)] = None
        return oldValue
    

    def remove(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is None:
            for index in range(0, self.currentIndex):
                if self.objectArray[index] is None:
                    numMoved = self.currentIndex - index - 1
                    if numMoved > 0:
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, index + 1, self.objectArray, index, numMoved)
                    self.objectArray[(setattr(self, "currentIndex", self.currentIndex - 1) or self.currentIndex)] = None
                    return True
        else:
            for index in range(0, self.currentIndex):
                if anyType == self.objectArray[index] or java_equals(anyType, self.objectArray[index]):
                    numMoved = self.currentIndex - index - 1
                    if numMoved > 0:
                        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(self.objectArray, index + 1, self.objectArray, index, numMoved)
                    self.objectArray[(setattr(self, "currentIndex", self.currentIndex - 1) or self.currentIndex)] = None
                    return True
        return False
    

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
    

    def addAll2(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.ensureCapacity(self.currentIndex + list_.currentIndex)
        listSize = list_.currentIndex
        for index in range(0, listSize):
            self.objectArray[((setattr(self, "currentIndex", self.currentIndex + 1) or self.currentIndex) - 1)] = list_.objectArray[index]
        return True
    

    def addAllList(self, list_):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        newObjectArray = list_.toArray()
        return self.addAll(newObjectArray)
    

    def addAll(self, newObjectArray):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        numSize = len(newObjectArray)
        self.ensureCapacity(self.currentIndex + numSize)
        __import__("ab.java.lang.System", fromlist=["System"]).System.arraycopy(newObjectArray, 0, self.objectArray, self.currentIndex, numSize)
        self.currentIndex += numSize
        return numSize != 0
    

    def ensureCapacity(self, minSize):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.objectArray)
        if minSize > oldCapacity:
            newCapacity = (int((oldCapacity * 3)) >> (int(1) & 31)) + 1
            if newCapacity < minSize:
                newCapacity = minSize
            self.objectArray = self.arrayUtil.copyOf(self.objectArray, newCapacity)
    

    def trimToSize(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        oldCapacity = len(self.objectArray)
        if self.currentIndex < oldCapacity:
            self.objectArray = self.arrayUtil.copyOf(self.objectArray, self.currentIndex)
    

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
    

    def lastIndexOf(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if anyType is None:
            for i in range(self.currentIndex - 1, 0 - 1, -1):
                if self.objectArray[i] is None:
                    return i
        else:
            for i in range(self.currentIndex - 1, 0 - 1, -1):
                if java_equals(anyType, self.objectArray[i]):
                    return i
        return -1
    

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
    

    def contains(self, anyType):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.indexOf(anyType) >= 0
    

    def toArray(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.arrayUtil.copyOf(self.objectArray, self.currentIndex)
    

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



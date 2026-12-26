# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.cache.AbstractArrayListPool import AbstractArrayListPool


@java_inherited_overloads
class BasicArrayListPool(AbstractArrayListPool):
    

    @java_hints(cacheableInterfaceFactoryInterface="CacheableInterfaceFactoryInterface")
    def __init__(self, cacheableInterfaceFactoryInterface):
        super(BasicArrayListPool, self).__init__(cacheableInterfaceFactoryInterface)
    

    def clear(self):
        self.buffers.clear()
    

    # throws Exception
    @java_hints(key="object")
    def remove(self, key):
        size = self.buffers.size()
        if size > 0:
            return self.buffers.removeAt((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        else:
            return self.cacheableInterfaceFactoryInterface.getInstance(key)
    

    # throws Exception
    @java_hints(usedList="BasicArrayList")
    def addAll(self, usedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = usedList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            anyType = usedList.objectArray[index]
            self.add(anyType)
        usedList.clear()
    

    # throws Exception
    @java_hints(usedList="BasicArrayList")
    def releaseUsedBackToPool(self, usedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = usedList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            list_ = usedList.objectArray[index]
            if list_.size() == 0:
                usedList.removeAt(index)
                self.add(list_)
# from org.allbinary.util.BasicArrayList import BasicArrayList



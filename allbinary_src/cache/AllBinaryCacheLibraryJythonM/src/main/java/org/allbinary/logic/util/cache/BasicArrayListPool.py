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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.cache.AbstractArrayListPool import AbstractArrayListPool


@java_inherited_overloads
class BasicArrayListPool(AbstractArrayListPool):
    

    def __init__(self, cacheableInterfaceFactoryInterface):
        super(BasicArrayListPool, self).__init__(cacheableInterfaceFactoryInterface)
    

    def clear(self):
        self.buffers.clear()
    

    # throws Exception
    def remove(self, key):
        size = self.buffers.size()
        if size > 0:
            return self.buffers.removeAt(size - 1)
        else:
            return self.cacheableInterfaceFactoryInterface.getInstance(key)
    

    # throws Exception
    def addAll(self, usedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = usedList.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            anyType = usedList.objectArray[index]
            self.add(anyType)
        usedList.clear()
    

    # throws Exception
    def releaseUsedBackToPool(self, usedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        index = usedList.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            list_ = usedList.objectArray[index]
            if list_.size() == 0:
                usedList.removeAt(index)
                self.add(list_)
# from org.allbinary.util.BasicArrayList import BasicArrayList



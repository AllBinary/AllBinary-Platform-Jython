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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.cache.PoolInterface import PoolInterface


class AbstractArrayListPool(PoolInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.commonStrings = CommonStrings.getInstance()
        self.buffers = BasicArrayListD()
        if "cacheableInterfaceFactoryInterface" not in vars(self): self.cacheableInterfaceFactoryInterface = None
    

    @java_hints(cacheableInterfaceFactoryInterface="CacheableInterfaceFactoryInterface")
    def __init__(self, cacheableInterfaceFactoryInterface):
        AbstractArrayListPool._init_fields(self)
        self.cacheableInterfaceFactoryInterface = cacheableInterfaceFactoryInterface
    

    # throws Exception
    def clear(self):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(key="object")
    def remove(self, key):
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    @java_hints(cacheableInterface="CacheableInterface")
    def add(self, cacheableInterface):
        self.buffers.add(cacheableInterface)
    

    # throws Exception
    @java_hints(cacheableInterfaces="list[CacheableInterface]")
    def addArray(self, cacheableInterfaces):
        for index in range(0, len(cacheableInterfaces)):
            self.buffers.add(cacheableInterfaces[index])
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD



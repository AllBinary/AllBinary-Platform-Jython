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
class BasicArrayListResetablePool(AbstractArrayListPool):
    

    def __init__(self, cacheableInterfaceFactoryInterface):
        super(BasicArrayListResetablePool, self).__init__(cacheableInterfaceFactoryInterface)
    

    def clear(self):
        pass
    

    # throws Exception
    def remove(self, key):
        size = self.buffers.size()
        if size > 0:
            return self.buffers.removeAt(size - 1)
        else:
            return self.cacheableInterfaceFactoryInterface.getInstance(key)



# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2007 AllBinary 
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



class PoolType(object):

    def _init_fields(self):
        if "cacheType" not in vars(self): self.cacheType = None
    

    def __init__(self, cacheType):
        PoolType._init_fields(self)
        self.cacheType = cacheType
    

    def getCacheType(self):
        return self.cacheType
    

    def toString(self):
        POOL_TYPE = "PoolType: "
        return POOL_TYPE + unicode(self.getCacheType())

    def __str__(self):
        return self.toString()



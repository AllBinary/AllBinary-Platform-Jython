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



class CachePolicy(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "maxTime" not in vars(self): self.maxTime = 0
        if "maxSize" not in vars(self): self.maxSize = 0
    

    def __init__(self, name, maxTime, maxSize):
        CachePolicy._init_fields(self)
        self.name = name
        self.setMaxTime(maxTime)
        self.setMaxSize(maxSize)
    

    def getMaxTime(self):
        return self.maxTime
    

    def setMaxTime(self, maxTime):
        self.maxTime = maxTime
    

    def getMaxSize(self):
        return self.maxSize
    

    def setMaxSize(self, maxSize):
        self.maxSize = maxSize
    

    def getName(self):
        return self.name



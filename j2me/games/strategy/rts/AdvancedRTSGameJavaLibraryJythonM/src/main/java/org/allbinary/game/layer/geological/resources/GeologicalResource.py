# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.geological.resources

from __future__ import absolute_import, division, print_function, unicode_literals



class GeologicalResource(object):

    def _init_fields(self):
        if "total" not in vars(self): self.total = 0
        if "initTotal" not in vars(self): self.initTotal = 0
    

    def __init__(self, initTotal):
        GeologicalResource._init_fields(self)
        self.initTotal = initTotal
        self.init()
    

    def init(self):
        self.setTotal(self.initTotal)
    

    def add(self, value):
        max = 2147483647
        if self.getTotal() + value > max:
            self.setTotal(max)
        else:
            self.setTotal(self.getTotal() + value)
    

    def remove(self, value):
        if self.getTotal() - value < 0:
            self.setTotal(0)
        else:
            self.setTotal(self.getTotal() - value)
    

    def getTotal(self):
        return self.total
    

    def setTotal(self, total):
        self.total = total



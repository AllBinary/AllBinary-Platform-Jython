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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class GeologicalResource(object):

    def _init_fields(self):
        if "total" not in vars(self): self.total = 0
        if "initTotal" not in vars(self): self.initTotal = 0
    

    @java_hints(initTotal="int")
    def __init__(self, initTotal):
        GeologicalResource._init_fields(self)
        self.initTotal = initTotal
        self.init()
    

    def init(self):
        self.setTotal(self.initTotal)
    

    @java_hints(value="int")
    def add(self, value):
        max = 2147483647
        if (_jw if [_jw for _jw in (self.getTotal() + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > max:
            self.setTotal(max)
        else:
            self.setTotal((_jw if [_jw for _jw in (self.getTotal() + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(value="int")
    def remove(self, value):
        if (_jw if [_jw for _jw in (self.getTotal() - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < 0:
            self.setTotal(0)
        else:
            self.setTotal((_jw if [_jw for _jw in (self.getTotal() - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def getTotal(self):
        return self.total
    

    @java_hints(total="int")
    def setTotal(self, total):
        self.total = total



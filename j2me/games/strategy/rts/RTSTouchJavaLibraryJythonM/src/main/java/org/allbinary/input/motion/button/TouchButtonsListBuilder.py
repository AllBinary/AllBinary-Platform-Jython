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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.motion.button.BaseTouchInput import BaseTouchInput


@java_inherited_overloads
class TouchButtonsListBuilder(BaseTouchInput):
    def _java_defaults(self):
        vars(self).setdefault("baseTouchInputList", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.baseTouchInputList = BasicArrayListD()

    def __init__(self):
        TouchButtonsListBuilder._java_defaults(self)
        super(TouchButtonsListBuilder, self).__init__()
        TouchButtonsListBuilder._init_fields(self)
    

    @java_hints(list_="BasicArrayList")
    def addList(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = self.baseTouchInputList.size()
        baseTouchInput = None
        for index in range(0, size):
            baseTouchInput = self.baseTouchInputList.get(index)
            list_.addAllList(baseTouchInput.getList())
    

    @java_hints(baseTouchInput="BaseTouchInput")
    def add(self, baseTouchInput):
        self.baseTouchInputList.add(baseTouchInput)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD



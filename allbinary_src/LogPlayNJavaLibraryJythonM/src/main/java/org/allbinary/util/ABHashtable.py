# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.util.Hashtable import Hashtable


@java_inherited_overloads
class ABHashtable(Hashtable):

    def __init__(self, *args):
        if len(args) == 1:
            ABHashtable._constructor1(self, *args)
        elif len(args) == 0:
            ABHashtable._constructor0(self, *args)
    

    @java_hints(initialCapacity="int")
    def _constructor1(self, initialCapacity):
        super(ABHashtable, self).__init__(initialCapacity)
    

    def _constructor0(self):
        super(ABHashtable, self).__init__()



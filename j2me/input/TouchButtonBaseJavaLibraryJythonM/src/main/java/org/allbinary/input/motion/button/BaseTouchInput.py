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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BaseTouchInput(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.commonStrings = CommonStrings.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        BaseTouchInput._init_fields(self)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.basicArrayListUtil.getImmutableInstance()
    

    def toString(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))

    def __str__(self):
        return self.toString()
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil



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
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS


@java_inherited_overloads
class ImmutableBasicArrayList(BasicArrayListS):
    def _java_defaults(self):
        vars(self).setdefault("name", None)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    @java_hints(name="str", size="int")
    def __init__(self, name, size):
        ImmutableBasicArrayList._java_defaults(self)
        super(ImmutableBasicArrayList, self).__init__(size)
        ImmutableBasicArrayList._init_fields(self)
        self.name = name
    

    @java_hints(e="object")
    def add(self, e):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.name, self)
        return True
    

    @java_hints(index="int", element="object")
    def addAt(self, index, element):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        ForcedLogUtil.log(self.name, self)
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil



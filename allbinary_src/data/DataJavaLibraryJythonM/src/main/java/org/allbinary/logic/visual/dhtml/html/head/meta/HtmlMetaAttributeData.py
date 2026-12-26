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
# package org.allbinary.logic.visual.dhtml.html.head.meta

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HtmlMetaAttributeData(object):

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
        if "name" not in vars(self): self.name = None
    

    @java_hints(id="int", value="str")
    def __init__(self, id, value):
        HtmlMetaAttributeData._init_fields(self)
        self.name = value
        self.id = id
    

    @java_hints(htmlMetaAttributeData="HtmlMetaAttributeData")
    def equals(self, htmlMetaAttributeData):
        if htmlMetaAttributeData.id == self.id:
            return True
        else:
            return False

    @java_hints(other="object")
    def __eq__(self, other):
        return self.equals(other)

    __hash__ = object.__hash__
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()



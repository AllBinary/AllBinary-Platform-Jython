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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RelativeRelationship(object):
    NULL_RELATIVE_RELATIONSHIP = None

    def _init_fields(self):
        if "typesAllowedList" not in vars(self): self.typesAllowedList = None
        if "x" not in vars(self): self.x = 0
        if "y" not in vars(self): self.y = 0
        if "z" not in vars(self): self.z = 0
    

    @java_hints(point="GPoint", typesAllowedList="BasicArrayList")
    def __init__(self, point, typesAllowedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        RelativeRelationship._init_fields(self)
        self.x = point.getX()
        self.y = point.getY()
        self.z = point.getZ()
        self.typesAllowedList = typesAllowedList
    

    def getX(self):
        return self.x
    

    def getY(self):
        return self.y
    

    def getZ(self):
        return self.z
    

    def getTypesAllowedList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.typesAllowedList
    

    @java_hints(typesAllowedList="BasicArrayList")
    def setTypesAllowedList(self, typesAllowedList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.typesAllowedList = typesAllowedList
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _RelativeRelationship_NULL_RELATIVE_RELATIONSHIP():
    from ab.org.allbinary.graphics.PointFactory import PointFactory
    from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
    return RelativeRelationship(PointFactory.getInstance().ZERO_ZERO, BasicArrayListUtil.getInstance().getImmutableInstance())

lazy_static(RelativeRelationship, "NULL_RELATIVE_RELATIONSHIP", _RelativeRelationship_NULL_RELATIVE_RELATIONSHIP)


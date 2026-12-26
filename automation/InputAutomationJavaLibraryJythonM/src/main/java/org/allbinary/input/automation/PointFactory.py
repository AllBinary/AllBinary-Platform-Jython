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
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from java.awt.Point import Point


class PointFactory(object):
    pointArray = [[None] * (3000) for _ in range(3000)]
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(x="int", y="int")
    def getInstance(x, y):
        point = PointFactory.pointArray[x][y]
        if point is None:
            point = ([_ja1 for _ja1 in (PointFactory.pointArray[x],)][0].__setitem__([_ji1 for _ji1 in (y,)][0], [_jv1 for _jv1 in (Point(x, y),)][0]) or _jv1)
        return point



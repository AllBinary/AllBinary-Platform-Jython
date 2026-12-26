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
# package org.allbinary.game.ag.layer.pickup.points

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PointsResources(object):
    SINGLETON = None

    def _init_fields(self):
        self.RESOURCE = "points_drop_20_by_20.png"
        self.RESOURCE_2 = "points_2_drop_20_by_20.png"
        self.RESOURCE_3 = "points_3_drop_20_by_20.png"
        self.RESOURCE_4 = "points_4_drop_20_by_20.png"
    

    def __init__(self):
        PointsResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PointsResources.SINGLETON


def _PointsResources_SINGLETON():
    return PointsResources()

lazy_static(PointsResources, "SINGLETON", _PointsResources_SINGLETON)


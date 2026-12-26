# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ABToGBUtil(object):
    instance = None

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        self.abCanvas = NullCanvas.NULL_CANVAS
        self.allBinaryGameLayerManager = AllBinaryGameLayerManager.getNullInstance()

    def __init__(self):
        ABToGBUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ABToGBUtil.instance
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager


def _ABToGBUtil_instance():
    return ABToGBUtil()

lazy_static(ABToGBUtil, "instance", _ABToGBUtil_instance)


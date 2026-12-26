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
# package org.allbinary.graphics.displayable

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CanvasStrings(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.CONSTRUCTOR = "MyCanvas::MyCanvas"
        self.PAUSE = "MyCanvas::pause"
        self.UN_PAUSE = "MyCanvas::unPause"
        self.SET_FULL_SCREEN_MODE = "setFullScreenMode"
        self.SIZE_CHANGED = "sizeChanged"
        self.SCALED_IMAGES = "scaledImages"
        self.PAINT = "paint"
        self.ON_DISPLAY_CHANGE_EVENT = "onDisplayChangeEvent"
        self.UPDATE_MEASUREMENT = "updateMeasurement"
        self.FD_WIDTH = " font/display width: "
        self.FD_HEIGHT = " font/display height: "
        self.EMPTY_CHILD_NAME_LIST = BasicArrayListUtil.getInstance().getImmutableInstance()
        self.ABOUT = "About"
        self.OPTIONS = "Options"
        self.FONT_ATLAS = "/font.png"
        self.OBJ_MODEL = "_obj"
        self.MD2_MODEL = "_md2"
        self._PNG = ".png"

    def __init__(self):
        CanvasStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CanvasStrings.instance
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _CanvasStrings_instance():
    return CanvasStrings()

lazy_static(CanvasStrings, "instance", _CanvasStrings_instance)


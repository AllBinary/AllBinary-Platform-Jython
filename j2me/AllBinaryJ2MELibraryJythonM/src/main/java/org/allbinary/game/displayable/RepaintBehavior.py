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
# package org.allbinary.game.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RepaintBehavior(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.NAME = "RepaintBehavior"

    def __init__(self):
        RepaintBehavior._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RepaintBehavior.instance
    

    @java_hints(canvas="Canvas")
    def repaint(self, canvas):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        pass
    

    @java_hints(canvas="Canvas")
    def onChangeRepaint(self, canvas):
        from ab.org.allbinary.game.displayable.RepaintRunnable import RepaintRunnable
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        features = Features.getInstance()
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        if features.isFeature(openGLFeatureFactory.OPENGL):
            DisplayInfoSingleton.getInstance().process()
        else:
            thread = JavaThread(target=RepaintRunnable(canvas).run, name=self.NAME)
            thread.start()
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.NullRunnable import NullRunnable


def _RepaintBehavior_instance():
    return RepaintBehavior()

lazy_static(RepaintBehavior, "instance", _RepaintBehavior_instance)


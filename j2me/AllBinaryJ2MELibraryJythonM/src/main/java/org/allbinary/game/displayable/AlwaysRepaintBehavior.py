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
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.RepaintBehavior import RepaintBehavior


@java_inherited_overloads
class AlwaysRepaintBehavior(RepaintBehavior):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("NAME_pAlwaysRepaintBehavior", None)

    def _init_fields(self):
        self.NAME_pAlwaysRepaintBehavior = "AlwaysRepaintBehavior"

    def __init__(self):
        AlwaysRepaintBehavior._java_defaults(self)
        super(AlwaysRepaintBehavior, self).__init__()
        AlwaysRepaintBehavior._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AlwaysRepaintBehavior.instanceC
    

    @java_hints(canvas="Canvas")
    def repaint(self, canvas):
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
            thread = JavaThread(target=RepaintRunnable(canvas).run, name=self.NAME_pAlwaysRepaintBehavior)
            thread.start()
    

    @java_hints(canvas="Canvas")
    def onChangeRepaint(self, canvas):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        pass
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.NullRunnable import NullRunnable


def _AlwaysRepaintBehavior_instanceC():
    return AlwaysRepaintBehavior()

lazy_static(AlwaysRepaintBehavior, "instanceC", _AlwaysRepaintBehavior_instanceC)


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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FullScreenUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return FullScreenUtil.instance
    

    # throws Exception
    @java_hints(fullScreenInterface="Canvas", commandListener="CommandListener")
    def initOnRun(self, fullScreenInterface, commandListener):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        (fullScreenInterface).waitOnNotify(0)
        if commandListener is not None:
            self.init(fullScreenInterface)
    

    @java_hints(fullScreenInterface="Canvas")
    def init(self, fullScreenInterface):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        mainFeatureFactory = MainFeatureFactory.getInstance()
        features = Features.getInstance()
        if features.isFeature(mainFeatureFactory.FULL_SCREEN):
            fullScreenInterface.setFullScreenMode(True)
        else:
            fullScreenInterface.setFullScreenMode(False)
    

    @java_hints(isFullScreen="bool")
    def isScreenChange(self, isFullScreen):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        mainFeatureFactory = MainFeatureFactory.getInstance()
        features = Features.getInstance()
        if features.isFeature(mainFeatureFactory.FULL_SCREEN) != isFullScreen:
            return True
        return False
    

    @java_hints(fullScreenInterface="Canvas")
    def isScreenChangeCanvas(self, fullScreenInterface):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        return self.isScreenChange(java_predicate(fullScreenInterface, "isFullScreenMode"))
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from javax.microedition.lcdui.CommandListener import CommandListener


def _FullScreenUtil_instance():
    return FullScreenUtil()

lazy_static(FullScreenUtil, "instance", _FullScreenUtil_instance)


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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable


@java_inherited_overloads
class GameCanvasPauseRunnable(GameRunnable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("allBinaryGameCanvas", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "allBinaryGameCanvas" not in vars(self): self.allBinaryGameCanvas = None
    

    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def __init__(self, allBinaryGameCanvas):
        GameCanvasPauseRunnable._java_defaults(self)
        super(GameCanvasPauseRunnable, self).__init__()
        GameCanvasPauseRunnable._init_fields(self)
        self.allBinaryGameCanvas = allBinaryGameCanvas
    

    def run(self):
        pass
    

    # throws Exception
    def processLoopSleep(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            features = Features.getInstance()
            isOpenGL = features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)
            if isOpenGL:
                self.allBinaryGameCanvas.processSleep()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings



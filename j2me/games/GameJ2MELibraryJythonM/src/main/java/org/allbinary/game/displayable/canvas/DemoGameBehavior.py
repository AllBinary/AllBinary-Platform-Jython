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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DemoGameBehavior(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        DemoGameBehavior._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DemoGameBehavior.instance
    

    # throws Exception
    def init(self):
        pass
    

    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def pause(self, allBinaryGameCanvas):
        pass
    

    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def unPause(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def updateTouch(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def updateScreenButtonPaintable(self, allBinaryGameCanvas):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        allBinaryGameCanvas.setTouchPaintableP(NullPaintable.getInstance())
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def setGameState(self, allBinaryGameCanvas):
        pass
    

    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def removeAllGameKeyInputListeners(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def updateEndGameProcessor(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def buildGame(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    @java_hints(allBinaryGameCanvas="AllBinaryGameCanvas")
    def run(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(GameTypeFactory.getInstance().BOT), self, commonStrings.RUN)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", allBinaryGameCanvas="AllBinaryGameCanvas", name="str", score="long", autoSubmit="bool", isLast="bool")
    def setHighScore(self, abeClientInformation, allBinaryGameCanvas, name, score, autoSubmit, isLast):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        pass
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings


def _DemoGameBehavior_instance():
    return DemoGameBehavior()

lazy_static(DemoGameBehavior, "instance", _DemoGameBehavior_instance)


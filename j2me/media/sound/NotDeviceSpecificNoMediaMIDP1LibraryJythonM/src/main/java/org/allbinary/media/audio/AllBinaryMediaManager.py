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
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


#NotDeviceSpecificNoMediaMIDP1Library
class AllBinaryMediaManager(object):
    CLASS_LOCK_OBJECT = None
    THIS = "AllBinaryMediaManagerNoMediaMIDP1"
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    def isMuted():
        return False
    

    @staticmethod
    @java_hints(aMuted="bool")
    def setMuted(aMuted):
        pass
    

    @staticmethod
    def update():
        return True
    

    # throws Exception
    @staticmethod
    @java_hints(soundsFactoryInterface="SoundsFactoryInterface")
    def init(soundsFactoryInterface):
        from ab.org.allbinary.media.audio.Sounds import Sounds
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonString = CommonStrings.getInstance()
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, commonString.INIT)
        ProgressCanvasFactory.getInstance().addNormalPortion(50, "Media Manager")
        Sounds(soundsFactoryInterface).init()
    

    # throws Exception
    @staticmethod
    @java_hints(soundsFactoryInterface="SoundsFactoryInterface")
    def shutdown(soundsFactoryInterface):
        from ab.org.allbinary.media.audio.Sounds import Sounds
        from ab.org.allbinary.media.audio.Sounds import Sounds
        from ab.org.allbinary.TsUtil import TsUtil
        Sounds(soundsFactoryInterface).stopAll()
        Sounds(soundsFactoryInterface).closeAll()
        TsUtil.getInstance().gc()
    

    @staticmethod
    @java_hints(stream="InputStream", type_="str")
    def createPlayerFromInputStream(stream, type_):
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonString = CommonStrings.getInstance()
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, "creatPlayer(InputStream)")
        return NoPlayer.NO_PLAYER
    

    @staticmethod
    @java_hints(locator="str")
    def createPlayer(locator):
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonString = CommonStrings.getInstance()
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, "creatPlayer(locator)")
        return NoPlayer.NO_PLAYER
    

    @staticmethod
    @java_hints(frequency="int", time="int", volume="int")
    def playTone(frequency, time, volume):
        with java_monitor(AllBinaryMediaManager.CLASS_LOCK_OBJECT):
            pass
    

    @staticmethod
    @java_hints(protocol="str")
    def getSupportedContentTypes(protocol):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().getArrayInstance()
    

    @staticmethod
    @java_hints(content_type="str")
    def getSupportedProtocols(content_type):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().getArrayInstance()
# from java.io.InputStream import InputStream
# from javax.microedition.media.Player import Player
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject


def _AllBinaryMediaManager_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(AllBinaryMediaManager, "CLASS_LOCK_OBJECT", _AllBinaryMediaManager_CLASS_LOCK_OBJECT)


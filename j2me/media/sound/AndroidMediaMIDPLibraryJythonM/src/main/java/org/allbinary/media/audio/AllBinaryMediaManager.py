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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


#AndroidMediaMIDPLibrary
class AllBinaryMediaManager(object):
    CLASS_LOCK_OBJECT = None
    THIS = "AllBinaryMediaManagerAndroid"
    mostUsedTotal = 0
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
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonString = CommonStrings.getInstance()
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, commonString.INIT)
        AllBinaryMediaManager.shutdown(soundsFactoryInterface)
        ProgressCanvasFactory.getInstance().addNormalPortion(50, "Media Manager")
        TsUtil.getInstance().gc()
        Sounds(soundsFactoryInterface).init()
        logUtil.putF(commonString.END, AllBinaryMediaManager.THIS, commonString.INIT)
    

    # throws Exception
    @staticmethod
    @java_hints(soundsFactoryInterface="SoundsFactoryInterface")
    def shutdown(soundsFactoryInterface):
        from ab.org.allbinary.media.audio.Sounds import Sounds
        from ab.org.allbinary.media.audio.AndroidMediaPlayerWrapper import AndroidMediaPlayerWrapper
        from ab.org.allbinary.media.audio.MediaPlayerUtil import MediaPlayerUtil
        from ab.org.allbinary.media.audio.Sounds import Sounds
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonString = CommonStrings.getInstance()
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, "shutdown")
        if java_predicate(soundsFactoryInterface, "isInitialized"):
            Sounds(soundsFactoryInterface).stopAll()
            soundInterfaceArray = soundsFactoryInterface.getSoundInterfaceArray()
            player = None
            player2 = None
            androidMediaPlayerWrapper = None
            for i in range(0, len(soundInterfaceArray)):
                if soundInterfaceArray[i] is not None:
                    player = soundInterfaceArray[i].getPlayerP()
                    if player is not None:
                        player2 = (player).getPlayerP()
                        if isinstance(player2, AndroidMediaPlayerWrapper):
                            androidMediaPlayerWrapper = player2
                            MediaPlayerUtil.getInstance().waitForMediaPlayer(androidMediaPlayerWrapper.getMediaPlayer())
                        else:
                            raise Exception("Unknown Property Player: " + (_js if [_js for _js in (__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(player)),)][0] is not None else "null"))
            Sounds(soundsFactoryInterface).closeAll()
            TsUtil.getInstance().gc()
            soundsFactoryInterface.setInitialized(False)
            AllBinaryMediaManager.mostUsedTotal = 0
        logUtil.putF(commonString.START, AllBinaryMediaManager.THIS, "shutdown")
    

    # throws Exception
    @staticmethod
    @java_hints(resource="str")
    def createPlayer(resource):
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.org.allbinary.media.audio.AndroidMediaPlayerWrapper import AndroidMediaPlayerWrapper
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        AllBinaryMediaManager.mostUsedTotal = AllBinaryMediaManager.mostUsedTotal + 1 if AllBinaryMediaManager.mostUsedTotal != 2147483647 else -2147483648
        logUtil = LogUtil.getInstance()
        if Features.getInstance().isFeature(GameFeatureFactory.getInstance().SOUND):
            try:
                return AndroidMediaPlayerWrapper(resource)
            except Exception as e:
                logUtil.put("Could not create AndroidMediaPlayerWrapper using NoPlayer at " + (_js if [_js for _js in (CommonLabels.getInstance().TOTAL_LABEL,)][0] is not None else "null") + unicode(AllBinaryMediaManager.mostUsedTotal), AllBinaryMediaManager.THIS, "createPlayer", e)
                return NoPlayer.NO_PLAYER
        else:
            return NoPlayer.NO_PLAYER
    

    # throws IOException, MediaException
    @staticmethod
    @java_hints(stream="InputStream", type_="str")
    def createPlayerFromInputStream(stream, type_):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.media.MediaException import MediaException
        from ab.javax.microedition.media.Player import Player
        raise MediaException("No Input Stream Player")
    

    # throws MediaException
    @staticmethod
    @java_hints(frequency="int", time="int", volume="int")
    def playTone(frequency, time, volume):
        from ab.javax.microedition.media.MediaException import MediaException
        with java_monitor(AllBinaryMediaManager.CLASS_LOCK_OBJECT):
            raise MediaException("No Tone Player")
    

    @staticmethod
    def isInitialized():
        return True
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.Player import Player
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject


def _AllBinaryMediaManager_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(AllBinaryMediaManager, "CLASS_LOCK_OBJECT", _AllBinaryMediaManager_CLASS_LOCK_OBJECT)


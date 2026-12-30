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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


#J2SEMediaMIDPMinimalJavaLibrary
class AllBinaryMediaManager(object):
    CLASS_LOCK_OBJECT = None
    THIS = "AllBinaryMediaManagerPC"
    CREATE_PLAYER = "createPlayer"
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
    

    # throws Exception
    @staticmethod
    @java_hints(resource="str")
    def createPlayer(resource):
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.org.allbinary.media.audio.PCClipWavPlayer import PCClipWavPlayer
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.java.io.BufferedInputStream import BufferedInputStream
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.media.Manager import Manager
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.audio.AudioContentTypeDataFactory import AudioContentTypeDataFactory
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        if resource is not None and Manager.TONE_DEVICE_LOCATOR is not None and resource.startswith(Manager.TONE_DEVICE_LOCATOR):
            return AllBinaryMediaManager.createPlayerFromInputStream(ByteArrayInputStream(NullUtil.getInstance().NULL_BYTE_ARRAY), AudioContentTypeDataFactory.getInstance().MIME_AUDIO_TONE.getName())
        elif Features.getInstance().isFeature(GameFeatureFactory.getInstance().SOUND):
            try:
                inputStream = ResourceUtil.getInstance().getResourceAsStream(resource)
                bufferedInputStream = BufferedInputStream(inputStream)
                return PCClipWavPlayer(bufferedInputStream)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                logUtil = LogUtil.getInstance()
                commonString = CommonStrings.getInstance()
                logUtil.put(commonString.EXCEPTION, AllBinaryMediaManager.THIS, AllBinaryMediaManager.CREATE_PLAYER, e)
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
        raise MediaException("No Impl")
    

    # throws MediaException
    @staticmethod
    @java_hints(frequency="int", time="int", volume="int")
    def playTone(frequency, time, volume):
        from ab.javax.microedition.media.MediaException import MediaException
        with java_monitor(AllBinaryMediaManager.CLASS_LOCK_OBJECT):
            raise MediaException("No Impl")
    

    @staticmethod
    def isInitialized():
        return True
# from java.io.BufferedInputStream import BufferedInputStream
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from javax.microedition.media.Manager import Manager
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.Player import Player
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.audio.AudioContentTypeDataFactory import AudioContentTypeDataFactory
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject


def _AllBinaryMediaManager_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(AllBinaryMediaManager, "CLASS_LOCK_OBJECT", _AllBinaryMediaManager_CLASS_LOCK_OBJECT)


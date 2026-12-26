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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class Sounds(object):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.soundStrings = SoundStrings.getInstance()
        if "soundsFactoryInterface" not in vars(self): self.soundsFactoryInterface = None
    

    @java_hints(soundsFactoryInterface="SoundsFactoryInterface")
    def __init__(self, soundsFactoryInterface):
        Sounds._init_fields(self)
        self.soundsFactoryInterface = soundsFactoryInterface
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.INIT)
        commonLabels = CommonLabels.getInstance()
        progressCanvas = ProgressCanvasFactory.getInstance()
        self.soundsFactoryInterface.init()
        soundInterfaceArray = self.soundsFactoryInterface.getSoundInterfaceArray()
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        indexInteger = None
        indexString = None
        stringBuffer = StringMaker()
        for i in range(0, len(soundInterfaceArray)):
            soundInterfaceCanBeNull = soundInterfaceArray[i]
            if soundInterfaceCanBeNull is not None:
                indexInteger = smallIntegerSingletonFactory.getAt(i)
                indexString = unicode(indexInteger)
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append(commonLabels.INDEX_LABEL)
                stringBuffer.append(indexString)
                stringBuffer.append(self.soundStrings.SOUND)
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(soundInterfaceCanBeNull)))
                self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.INIT)
                soundInterfaceCanBeNull.init()
                progressCanvas.addNormalPortion(100, unicode(StringMaker().append(self.soundStrings.INIT_SOUND).append(indexString)))
        self.soundsFactoryInterface.setInitialized(True)
        self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.INIT)
    

    # throws Exception
    def stopAll(self):
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        self.logUtil.putF(self.commonStrings.START, self, self.soundStrings.STOP_ALL)
        soundInterfaceArray = self.soundsFactoryInterface.getSoundInterfaceArray()
        progressCanvas = ProgressCanvasFactory.getInstance()
        player = None
        for index in range(0, len(soundInterfaceArray)):
            if soundInterfaceArray[index] is not None:
                player = soundInterfaceArray[index].getPlayerP()
                if player is not None:
                    player.stop()
                    progressCanvas.addPortion(100, self.soundStrings.STOPPING_SOUND, index)
    

    # throws Exception
    def closeAll(self):
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        self.logUtil.putF(self.commonStrings.START, self, self.soundStrings.CLOSE_ALL)
        soundInterfaceArray = self.soundsFactoryInterface.getSoundInterfaceArray()
        progressCanvas = ProgressCanvasFactory.getInstance()
        player = None
        for index in range(0, len(soundInterfaceArray)):
            if soundInterfaceArray[index] is not None:
                player = soundInterfaceArray[index].getPlayerP()
                if player is not None:
                    player.close()
                    progressCanvas.addPortion(100, self.soundStrings.CLOSING_SOUND, index)
# from javax.microedition.media.Player import Player
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
from ab.org.allbinary.media.audio.SoundStrings import SoundStrings



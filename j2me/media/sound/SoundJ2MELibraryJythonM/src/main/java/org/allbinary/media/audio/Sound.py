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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.audio.SoundInterface import SoundInterface


class Sound(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(SoundInterface, object))

    def _init_fields(self):
        if "resource" not in vars(self): self.resource = None
        self.player = NoPlayer.NO_PLAYER
    

    @java_hints(resource="str")
    def __init__(self, resource):
        Sound._init_fields(self)
        self.resource = resource
    

    def getResource(self):
        return self.resource
    

    def getPlayerP(self):
        from ab.javax.microedition.media.Player import Player
        return self.player
    

    @java_hints(player="Player")
    def setPlayerP(self, player):
        from ab.javax.microedition.media.Player import Player
        self.player = player
    

    # throws Exception
    def init(self):
        pass
    

    def getDuration(self):
        return -1
    

    def run(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.player.start()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN)
# from javax.microedition.media.Player import Player
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.audio.NoPlayer import NoPlayer



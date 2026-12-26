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
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlayerStateUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        self.UNREALIZED = "UNREALIZED"
        self.REALIZED = "REALIZED"
        self.PREFETCHED = "PREFETCHED"
        self.STARTED = "STARTED"
        self.CLOSED = "CLOSED"

    def __init__(self):
        PlayerStateUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PlayerStateUtil.instance
    

    @java_hints(state="int")
    def convert(self, state):
        from ab.javax.microedition.media.Player import Player
        if state == Player.UNREALIZED:
            return self.UNREALIZED
        elif state == Player.REALIZED:
            return self.REALIZED
        elif state == Player.PREFETCHED:
            return self.PREFETCHED
        elif state == Player.STARTED:
            return self.STARTED
        elif state == Player.CLOSED:
            return self.CLOSED
        return self.commonStrings.UNKNOWN
# from javax.microedition.media.Player import Player
# from org.allbinary.string.CommonStrings import CommonStrings


def _PlayerStateUtil_instance():
    return PlayerStateUtil()

lazy_static(PlayerStateUtil, "instance", _PlayerStateUtil_instance)


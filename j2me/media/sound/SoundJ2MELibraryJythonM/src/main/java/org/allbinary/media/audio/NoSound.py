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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.Sound import Sound


@java_inherited_overloads
class NoSound(Sound):
    instance = None
    

    @staticmethod
    def getInstance():
        return NoSound.instance
    

    def __init__(self):
        from ab.org.allbinary.media.audio.NoPlayer import NoPlayer
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(NoSound, self).__init__(StringUtil.getInstance().EMPTY_STRING)
        self.setPlayerP(NoPlayer.NO_PLAYER)
# from org.allbinary.logic.string.StringUtil import StringUtil


def _NoSound_instance():
    return NoSound()

lazy_static(NoSound, "instance", _NoSound_instance)


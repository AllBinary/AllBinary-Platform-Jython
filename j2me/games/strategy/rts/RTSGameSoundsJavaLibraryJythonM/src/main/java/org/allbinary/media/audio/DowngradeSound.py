# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.CompositeSound import CompositeSound


@java_inherited_overloads
class DowngradeSound(CompositeSound):
    soundInterface = None
    

    def __init__(self):
        super(DowngradeSound, self).__init__("resource:/wav/downgrade.wav")
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.media.audio.Sound import Sound
        return DowngradeSound.soundInterface
# from org.allbinary.media.audio.Sound import Sound


def _DowngradeSound_soundInterface():
    from ab.org.allbinary.media.audio.Sound import Sound
    return DowngradeSound()

lazy_static(DowngradeSound, "soundInterface", _DowngradeSound_soundInterface)


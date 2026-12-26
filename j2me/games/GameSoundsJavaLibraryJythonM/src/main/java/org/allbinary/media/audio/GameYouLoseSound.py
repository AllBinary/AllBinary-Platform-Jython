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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.CompositeSound import CompositeSound


#Use 8hz16bitmono for most J2ME
@java_inherited_overloads
class GameYouLoseSound(CompositeSound):
    soundInterface = None
    

    def __init__(self):
        super(GameYouLoseSound, self).__init__("resource:/wav/youlose.wav")
    

    @staticmethod
    def getInstance():
        return GameYouLoseSound.soundInterface


def _GameYouLoseSound_soundInterface():
    return GameYouLoseSound()

lazy_static(GameYouLoseSound, "soundInterface", _GameYouLoseSound_soundInterface)


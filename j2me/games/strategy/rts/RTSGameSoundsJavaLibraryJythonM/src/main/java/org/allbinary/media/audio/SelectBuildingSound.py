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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.CompositeSound import CompositeSound


@java_inherited_overloads
class SelectBuildingSound(CompositeSound):
    soundInterface = None
    

    def __init__(self):
        super(SelectBuildingSound, self).__init__("resource:/wav/select_building.wav")
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.media.audio.Sound import Sound
        return SelectBuildingSound.soundInterface
# from org.allbinary.media.audio.Sound import Sound


def _SelectBuildingSound_soundInterface():
    from ab.org.allbinary.media.audio.Sound import Sound
    return SelectBuildingSound()

lazy_static(SelectBuildingSound, "soundInterface", _SelectBuildingSound_soundInterface)


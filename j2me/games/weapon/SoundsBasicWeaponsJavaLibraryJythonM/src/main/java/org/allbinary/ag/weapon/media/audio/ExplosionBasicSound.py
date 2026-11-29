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
# package org.allbinary.ag.weapon.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.CompositeSound import CompositeSound


@java_inherited_overloads
class ExplosionBasicSound(CompositeSound):
    soundInterface = None
    

    def __init__(self):
        super(ExplosionBasicSound, self).__init__("resource:/wav/explosion.wav")
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.media.audio.Sound import Sound
        return ExplosionBasicSound.soundInterface
# from org.allbinary.media.audio.Sound import Sound


def _ExplosionBasicSound_soundInterface():
    from ab.org.allbinary.media.audio.Sound import Sound
    return ExplosionBasicSound()

lazy_static(ExplosionBasicSound, "soundInterface", _ExplosionBasicSound_soundInterface)


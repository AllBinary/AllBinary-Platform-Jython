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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.BaseSoundsFactory import BaseSoundsFactory


@java_inherited_overloads
class EarlySoundsFactory(BaseSoundsFactory):
    instance = None

    def __init__(self):
        super(EarlySoundsFactory, self).__init__()
    

    # throws Exception
    def getSoundInterfaceArray(self):
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        soundInterfaceArray = [None] * (2)
        index = 0
        index = index + 1
        soundInterfaceArray[(index - 1)] = SelectSound.getInstance()
        index = index + 1
        soundInterfaceArray[(index - 1)] = ErrorSound.getInstance()
        return soundInterfaceArray
    

    @staticmethod
    def getInstance():
        return EarlySoundsFactory.instance


def _EarlySoundsFactory_instance():
    return EarlySoundsFactory()

lazy_static(EarlySoundsFactory, "instance", _EarlySoundsFactory_instance)


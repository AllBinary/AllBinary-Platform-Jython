# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class SoundStrings(object):
    instance = None

    def _init_fields(self):
        self.STOP_ALL = "stopAll"
        self.CLOSE_ALL = "closeAll"
        self.SOUND = " Sound: "
        self.INIT_SOUND = "Initializing Sound: "
        self.STOPPING_SOUND = "Stopping Sound: "
        self.CLOSING_SOUND = "Closing Sound: "

    def __init__(self):
        SoundStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SoundStrings.instance


def _SoundStrings_instance():
    return SoundStrings()

lazy_static(SoundStrings, "instance", _SoundStrings_instance)


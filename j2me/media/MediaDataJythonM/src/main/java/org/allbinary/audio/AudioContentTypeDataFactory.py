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
# package org.allbinary.audio

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AudioContentTypeDataFactory(object):
    instance = None

    def _init_fields(self):
        self.MIME_AUDIO_TONE = AudioContentTypeData("audio/x-tone-seq")
        self.MIME_AUDIO_AMR = AudioContentTypeData("audio/amr")
        self.MIME_AUDIO_AMR_WB = AudioContentTypeData("audio/amr-wb")
        self.MIME_AUDIO_WAV = AudioContentTypeData("audio/x-wav")
        self.MIME_AUDIO_MIDI = AudioContentTypeData("audio/midi")
        self.MIME_AUDIO_SP_MIDI = AudioContentTypeData("audio/sp-midi")
    

    @staticmethod
    def getInstance():
        return AudioContentTypeDataFactory.instance
    

    def __init__(self):
        AudioContentTypeDataFactory._init_fields(self)
from ab.org.allbinary.audio.AudioContentTypeData import AudioContentTypeData


def _AudioContentTypeDataFactory_instance():
    return AudioContentTypeDataFactory()

lazy_static(AudioContentTypeDataFactory, "instance", _AudioContentTypeDataFactory_instance)


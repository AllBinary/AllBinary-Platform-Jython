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
from ab.javax.sound.sampled.Clip import Clip


class NullClip(Clip):
    NULL_CONTROL = None
    

    # throws LineUnavailableException
    def open_j4(self, format, data, offset, bufferSize):
        from ab.javax.sound.sampled.AudioFormat import AudioFormat
        from ab.javax.sound.sampled.LineUnavailableException import LineUnavailableException
        pass
    

    # throws LineUnavailableException, IOException
    def open_j1(self, stream):
        from ab.javax.sound.sampled.AudioInputStream import AudioInputStream
        from ab.javax.sound.sampled.LineUnavailableException import LineUnavailableException
        pass
    

    def getFrameLength(self):
        return 0
    

    def getMicrosecondLength(self):
        return 0
    

    def setFramePosition(self, frames):
        pass
    

    def setMicrosecondPosition(self, microseconds):
        pass
    

    def setLoopPoints(self, start, end):
        pass
    

    def loop(self, count):
        pass
    

    def drain(self):
        pass
    

    def flush(self):
        pass
    

    def start(self):
        pass
    

    def stop(self):
        pass
    

    def isRunning(self):
        return False
    

    def isActive(self):
        return False
    

    def getFormat(self):
        from ab.org.allbinary.media.audio.NullAudioFormat import NullAudioFormat
        from ab.javax.sound.sampled.AudioFormat import AudioFormat
        return NullAudioFormat.NULL_AUDIO_FORMAT
    

    def getBufferSize(self):
        return 0
    

    def available(self):
        return 0
    

    def getFramePosition(self):
        return 0
    

    def getLongFramePosition(self):
        return 0
    

    def getMicrosecondPosition(self):
        return 0
    

    def getLevel(self):
        return 0.0
    

    def getLineInfo(self):
        from ab.org.allbinary.media.audio.NullAudioFormat import NullAudioFormat
        return Info(type(self), NullAudioFormat.NULL_AUDIO_FORMAT)
    

    # throws LineUnavailableException
    def open_j0(self):
        from ab.javax.sound.sampled.LineUnavailableException import LineUnavailableException
        pass

    def open(self, *args):
        implementation = NullClip.__dict__.get("open_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullClip)(*args)
        return super(NullClip, self).open(*args)
    

    def close(self):
        pass
    

    def isOpen(self):
        return False
    

    def getControls(self):
        from ab.javax.sound.sampled.Control import Control
        return [None] * (0)
    

    def isControlSupported(self, control):
        return False
    

    def getControl(self, control):
        from ab.javax.sound.sampled.Control import Control
        return NullClip.NULL_CONTROL
    

    def addLineListener(self, listener):
        from ab.javax.sound.sampled.LineListener import LineListener
        pass
    

    def removeLineListener(self, listener):
        from ab.javax.sound.sampled.LineListener import LineListener
        pass
# from java.io.IOException import IOException
# from javax.sound.sampled.AudioFormat import AudioFormat
# from javax.sound.sampled.AudioInputStream import AudioInputStream
# from javax.sound.sampled.BooleanControl import BooleanControl
# from javax.sound.sampled.Control import Control
# from javax.sound.sampled.Control.Type import Type
# from javax.sound.sampled.DataLine.Info import Info
# from javax.sound.sampled.LineListener import LineListener
# from javax.sound.sampled.LineUnavailableException import LineUnavailableException


def _NullClip_NULL_CONTROL():
    from ab.org.allbinary.media.audio.NullJ2SEControl import NullJ2SEControl
    from ab.javax.sound.sampled.BooleanControl import BooleanControl
    return NullJ2SEControl(BooleanControl.Type.MUTE)

lazy_static(NullClip, "NULL_CONTROL", _NullClip_NULL_CONTROL)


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

import time
from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MediaPlayerUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        MediaPlayerUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return MediaPlayerUtil.instance
    

    # throws Exception
    def waitForMediaPlayer(self, mediaPlayer):
        from ab.android.media.MediaPlayer import MediaPlayer
        MESSAGE = "Not Stopped Waiting"
        METHOD_NAME = "wait"
        index = 0
        while java_predicate(mediaPlayer, "isPlaying") and index < 50:
            self.logUtil.putF(MESSAGE, self, METHOD_NAME)
            time.sleep((100) / 1000)
            index += 1
# from android.media.MediaPlayer import MediaPlayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _MediaPlayerUtil_instance():
    return MediaPlayerUtil()

lazy_static(MediaPlayerUtil, "instance", _MediaPlayerUtil_instance)


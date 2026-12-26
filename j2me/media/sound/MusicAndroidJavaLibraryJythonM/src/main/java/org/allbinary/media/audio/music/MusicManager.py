# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.audio.music

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class MusicManager(object):

    def _init_fields(self):
        from ab.org.allbinary.android.AndroidServicesUtil import AndroidServicesUtil
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.string.CommonStateStrings import CommonStateStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.PLAY = "Play "
        self.FOR = " for: "
        self.commonStrings = CommonStrings.getInstance()
        self.musicStrings = MusicStrings.getInstance()
        self.commonStateStrings = CommonStateStrings.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        self.resourceUtil = ResourceUtil.getInstance()
        self.androidServicesUtil = AndroidServicesUtil.getInstance()
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.timeDelayHelper = TimeDelayHelper(0)
        self.timeDelayHelper2 = TimeDelayHelper(1200)
        if "songList" not in vars(self): self.songList = None
        self.currentSongSound = NoSound.getInstance()
        self.nextSongSound = NoSound.getInstance()
        self.leftVolume = 100
        self.rightVolume = 100
        if "musicServiceClass" not in vars(self): self.musicServiceClass = None
        if "currentIntent" not in vars(self): self.currentIntent = None
    

    @java_hints(musicServiceClass="type", songList="BasicArrayList")
    def __init__(self, musicServiceClass, songList):
        from ab.android.content.Intent import Intent
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        MusicManager._init_fields(self)
        PreLogUtil.put((self.commonStateStrings.CONTEXT if self.commonStateStrings.CONTEXT is not None else "null") + java_str(self.resourceUtil.getContext()), self, self.commonStrings.CONSTRUCTOR)
        self.musicServiceClass = musicServiceClass
        self.currentIntent = Intent(self.resourceUtil.getContext(), musicServiceClass)
        self.songList = songList
    

    @java_hints(nextSongSound="Sound", leftVolume="int", rightVolume="int")
    def nextSong(self, nextSongSound, leftVolume, rightVolume):
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.Sound import Sound
        if nextSongSound is None:
            nextSongSound = NoSound.getInstance()
        self.nextSongSound = nextSongSound
        self.leftVolume = leftVolume
        self.rightVolume = rightVolume
        self.reset()
    

    def reset(self):
        self.timeDelayHelper.delay = 0
    

    def process(self):
        if self.songList.size() == 0:
            return
        if self.timeDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            self.startNewSong()
            return
        if self.timeDelayHelper2.isTime(self.gameTickTimeDelayHelper.startTime):
            if self.androidServicesUtil.isServiceRunning(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(self.musicServiceClass)):
                pass
            else:
                self.startNewSong()
    

    def show(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.audio.Sound import Sound
        index = self.songList.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            sound = self.songList.get(index)
            duration = int(sound.getDuration())
            PreLogUtil.put(unicode(StringMaker().append(self.PLAY).append(sound.getResource()).append(self.FOR).appendlong(duration)), self, self.commonStrings.PROCESS)
    

    def startNewSong(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.Sound import Sound
        try:
            self.resourceUtil.getContext().stopService(self.currentIntent)
            if self.nextSongSound is NoSound.getInstance():
                self.currentSongSound = self.basicArrayListUtil.getRandom(self.songList)
            else:
                self.currentSongSound = self.nextSongSound
                self.nextSongSound = NoSound.getInstance()
            duration = int(self.currentSongSound.getDuration())
            PreLogUtil.put(unicode(StringMaker().append(self.PLAY).append(self.currentSongSound.getResource()).append(self.FOR).appendlong(duration)), self, self.commonStrings.PROCESS)
            self.timeDelayHelper.delay = (_jw if [_jw for _jw in (duration,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            self.currentIntent.putExtra(self.musicStrings.SONG_EXTRA, int(self.resourceUtil.getResourceId(self.currentSongSound.getResource())))
            self.currentIntent.putExtra(self.musicStrings.LEFT_VOLUME, self.leftVolume)
            self.currentIntent.putExtra(self.musicStrings.RIGHT_VOLUME, self.rightVolume)
            self.resourceUtil.getContext().startService(self.currentIntent)
        except Exception as e:
            resource = StringUtil.getInstance().EMPTY_STRING
            if self.currentSongSound is not None:
                resource = self.currentSongSound.getResource()
            PreLogUtil.putOE((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (resource if resource is not None else "null"), self, self.commonStrings.PROCESS, e)
    

    # throws Exception
    def stop(self):
        self.resourceUtil.getContext().stopService(self.currentIntent)
    

    @staticmethod
    @java_hints(activity="Activity", musicServiceClass="type")
    def pause(activity, musicServiceClass):
        from ab.android.app.Activity import Activity
        from ab.android.content.Context import Context
        from ab.android.content.Intent import Intent
        from ab.org.allbinary.string.CommonStateStrings import CommonStateStrings
        commonStateStrings = CommonStateStrings.getInstance()
        musicPauseIntent = Intent(activity, musicServiceClass)
        musicPauseIntent.putExtra(commonStateStrings.ON_START_COMMAND, 1)
        activity.startService(musicPauseIntent)
    

    @staticmethod
    @java_hints(activity="Activity", musicServiceClass="type")
    def resume(activity, musicServiceClass):
        from ab.android.app.Activity import Activity
        from ab.android.content.Intent import Intent
        from ab.org.allbinary.android.AndroidServicesUtil import AndroidServicesUtil
        from ab.org.allbinary.string.CommonStateStrings import CommonStateStrings
        if AndroidServicesUtil.getInstance().isServiceRunning(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(musicServiceClass)):
            commonStateStrings = CommonStateStrings.getInstance()
            musicResumeIntent = Intent(activity, musicServiceClass)
            musicResumeIntent.putExtra(commonStateStrings.ON_START_COMMAND, 2)
            activity.startService(musicResumeIntent)
# from android.app.Activity import Activity
# from android.content.Context import Context
# from android.content.Intent import Intent
# from org.allbinary.android.AndroidServicesUtil import AndroidServicesUtil
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.audio.NoSound import NoSound
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.string.CommonStateStrings import CommonStateStrings
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
from ab.org.allbinary.media.audio.music.MusicStrings import MusicStrings



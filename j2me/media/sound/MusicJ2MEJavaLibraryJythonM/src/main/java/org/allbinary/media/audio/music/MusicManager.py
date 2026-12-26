# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.audio.music

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.javax.microedition.media.PlayerListener import PlayerListener


class MusicManager(object):
    #Handle Media ending for Avian
    class MusicManagerPlayerListener(PlayerListener):

        def _init_fields(self):
            if "musicManager" not in vars(self): self.musicManager = None
        

        @java_hints(musicManager="MusicManager")
        def __init__(self, musicManager):
            MusicManager.MusicManagerPlayerListener._init_fields(self)
            self.musicManager = musicManager
        

        @java_hints(player="Player", event="str", eventData="object")
        def playerUpdate(self, player, event, eventData):
            from ab.javax.microedition.media.Player import Player
            from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
            PreLogUtil.put(event, self, self.musicManager.commonStrings.PROCESS)
            if event == PlayerListener.END_OF_MEDIA or event == PlayerListener.STOPPED or event == PlayerListener.CLOSED:
                self.musicManager.reset()

    def _init_fields(self):
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.PlayerStateUtil import PlayerStateUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.playerStateUtil = PlayerStateUtil.getInstance()
        self.timeDelayHelper = TimeDelayHelper(0)
        self.playerListener = java_new_inner(self, MusicManager.MusicManagerPlayerListener, self)
        self.PLAY = "Play "
        self.SONG = " for: "
        self.NEXT_SONG = java_str(CommonLabels.getInstance().NEXT) + " Song: "
        self.STOPPING = "Stopping Current Song: "
        self.ENDING = "Ending Current Song: "
        self.WAITING_FOR_MEDIA_TO_END = "Waiting for media to end"
        self.ALREADY_PLAYING = "Already Playing: "
        self.ALREADY_ENDED = "Last Song already ended: "
        if "songList" not in vars(self): self.songList = None
        self.currentSongSound = NoSound.getInstance()
        self.nextSongSound = NoSound.getInstance()
        if "reset_field" not in vars(self): self.reset_field = False
        if "noDuration" not in vars(self): self.noDuration = False
        self.stopped = True
    

    @java_hints(musicServiceClass="type", songList="BasicArrayList")
    def __init__(self, musicServiceClass, songList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        MusicManager._init_fields(self)
        self.songList = songList
    

    def startNewSong(self):
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.Sound import Sound
        if self.nextSongSound is NoSound.getInstance():
            randomSongSound = self.basicArrayListUtil.getRandom(self.songList)
            self.nextSong(randomSongSound, 0, 0)
        self.process()
    

    @java_hints(nextSongSound="Sound", leftVolume="int", rightVolume="int")
    def nextSong(self, nextSongSound, leftVolume, rightVolume):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.audio.Sound import Sound
        PreLogUtil.put(unicode(StringMaker().append(self.NEXT_SONG).append(nextSongSound.getResource())), self, self.commonStrings.PROCESS)
        self.nextSongSound = nextSongSound
        self.reset()
        self.stopped = False
    

    def reset(self):
        self.reset_field = True
    

    def process(self):
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.AvianUtil import AvianUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.Sound import Sound
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        try:
            if self.stopped:
                return
            if self.songList.size() == 0:
                return
            if (self.timeDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime) and not (self.noDuration)) or self.reset_field:
                self.reset_field = False
                self.noDuration = False
                endingCurrentSongSound = self.currentSongSound
                nextSongSound = self.nextSongSound
                self.nextSongSound = NoSound.getInstance()
                if nextSongSound is NoSound.getInstance():
                    self.currentSongSound = BasicArrayListUtil.getInstance().getRandom(self.songList)
                else:
                    self.currentSongSound = nextSongSound
                startingCurrentSongSound = self.currentSongSound
                duration = int(self.currentSongSound.getDuration())
                self.timeDelayHelper.delay = (_jw if [_jw for _jw in (duration,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                if duration <= 0:
                    NO_DURATION_FOR = "No Duration for: "
                    PreLogUtil.put(unicode(StringMaker().append(NO_DURATION_FOR).append(self.currentSongSound.getResource())), self, self.commonStrings.PROCESS)
                    self.currentSongSound.getPlayerP().addPlayerListener(self.playerListener)
                    self.noDuration = True
                if endingCurrentSongSound is not NoSound.getInstance():
                    if endingCurrentSongSound is startingCurrentSongSound and endingCurrentSongSound.getPlayerP().getState() == Player.STARTED:
                        PreLogUtil.put(unicode(StringMaker().append(self.ALREADY_PLAYING).append(endingCurrentSongSound.getResource())), self, self.commonStrings.PROCESS)
                        PreLogUtil.put(unicode(StringMaker().append(self.STOPPING).append(endingCurrentSongSound.getResource()).append(self.SONG).appendlong(duration)), self, self.commonStrings.PROCESS)
                        endingCurrentSongSound.getPlayerP().stop()
                        self.waitForStateChange(endingCurrentSongSound, startingCurrentSongSound)
                    else:
                        if endingCurrentSongSound.getPlayerP().getState() == Player.STARTED:
                            PreLogUtil.put(unicode(StringMaker().append(self.STOPPING).append(endingCurrentSongSound.getResource()).append(self.SONG).appendlong(duration)), self, self.commonStrings.PROCESS)
                            endingCurrentSongSound.getPlayerP().stop()
                            self.waitForStateChange(endingCurrentSongSound, startingCurrentSongSound)
                        else:
                            PreLogUtil.put(unicode(StringMaker().append(self.ALREADY_ENDED).append(self.PLAY).append(startingCurrentSongSound.getResource())), self, self.commonStrings.PROCESS)
                            if java_predicate(AvianUtil, "isAvian"):
                                endingCurrentSongSound.getPlayerP().stop()
                                startingCurrentSongSound.getPlayerP().stop()
                            startingCurrentSongSound.getPlayerP().start()
                else:
                    PreLogUtil.put(unicode(StringMaker().append(self.PLAY).append(self.currentSongSound.getResource()).append(self.SONG).appendlong(duration)), self, self.commonStrings.PROCESS)
                    self.currentSongSound.getPlayerP().start()
        except Exception as e:
            resource = StringUtil.getInstance().EMPTY_STRING
            if self.currentSongSound is not NoSound.getInstance():
                resource = self.currentSongSound.getResource()
            PreLogUtil.putOE((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (resource if resource is not None else "null"), self, self.commonStrings.PROCESS, e)
    

    # throws Exception
    @java_hints(endingCurrentSongSound="Sound", startingCurrentSongSound="Sound")
    def waitForStateChange(self, endingCurrentSongSound, startingCurrentSongSound):
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.audio.Sound import Sound
        while endingCurrentSongSound.getPlayerP().getState() == Player.STARTED:
            PreLogUtil.put(self.WAITING_FOR_MEDIA_TO_END, self, self.commonStrings.PROCESS)
            time.sleep((100) / 1000)
        PreLogUtil.put(unicode(StringMaker().append(self.playerStateUtil.convert(endingCurrentSongSound.getPlayerP().getState())).append(self.commonSeps.SPACE).append(self.PLAY).append(startingCurrentSongSound.getResource())), self, self.commonStrings.PROCESS)
        startingCurrentSongSound.getPlayerP().start()
    

    # throws Exception
    def stop(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.audio.NoSound import NoSound
        from ab.org.allbinary.media.audio.Sound import Sound
        try:
            currentSongSound = self.currentSongSound
            if currentSongSound is not NoSound.getInstance():
                self.stopped = True
                PreLogUtil.put(unicode(StringMaker().append(self.ENDING).append(currentSongSound.getResource())), self, self.commonStrings.PROCESS)
                currentSongSound.getPlayerP().stop()
            self.timeDelayHelper.setStartTime(0)
            PreLogUtil.put(unicode(StringMaker().append(self.commonStrings.END).append(StringUtil.getInstance().toString(currentSongSound))), self, self.commonStrings.END)
        except Exception as e:
            resource = StringUtil.getInstance().EMPTY_STRING
            if self.currentSongSound is not NoSound.getInstance():
                resource = self.currentSongSound.getResource()
            PreLogUtil.putOE((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (resource if resource is not None else "null"), self, self.commonStrings.END, e)
# from org.allbinary.thread.ARunnable import ARunnable
# from javax.microedition.media.Player import Player
# from org.allbinary.AvianUtil import AvianUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.audio.NoSound import NoSound
# from org.allbinary.media.audio.PlayerStateUtil import PlayerStateUtil
# from org.allbinary.media.audio.Sound import Sound
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil



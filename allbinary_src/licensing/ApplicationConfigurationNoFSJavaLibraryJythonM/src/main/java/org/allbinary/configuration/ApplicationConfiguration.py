# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ApplicationConfiguration(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.fullscreen = True
        self.showTitleBar = False
        self.progressBarView = False
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if ApplicationConfiguration.instance is NullUtil.getInstance().NULL_OBJECT:
            ApplicationConfiguration.instance = ApplicationConfiguration()
        return ApplicationConfiguration.instance
    

    def __init__(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        ApplicationConfiguration._init_fields(self)
        try:
            self.read()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    # throws Exception
    def read(self):
        self.setFullscreen(True)
        self.setProgressBarView(False)
        self.setShowTitleBar(False)
        self.logUtil.putF("Read Configuration: " + (_js if [_js for _js in (unicode(self),)][0] is not None else "null"), self, "read")
    

    # throws Exception
    def write(self):
        pass
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def update(self, gameFeature):
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        if gameFeature is MainFeatureFactory.getInstance().FULL_SCREEN:
            features = Features.getInstance()
            if features.isFeature(gameFeature):
                if not (java_predicate(self, "isFullscreen")):
                    self.setFullscreen(True)
                    self.write()
            else:
                if java_predicate(self, "isFullscreen"):
                    self.setFullscreen(False)
                    self.write()
    

    @java_hints(fullscreen="bool")
    def setFullscreen(self, fullscreen):
        self.fullscreen = fullscreen
    

    def isFullscreen(self):
        return self.fullscreen
    

    @java_hints(showTitleBar="bool")
    def setShowTitleBar(self, showTitleBar):
        self.showTitleBar = showTitleBar
    

    def isShowTitleBar(self):
        return self.showTitleBar
    

    @java_hints(progressBarView="bool")
    def setProgressBarView(self, progressBarView):
        self.progressBarView = progressBarView
    

    def isProgressBarView(self):
        return self.progressBarView
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("isFullscreen: ")
        stringBuffer.appendboolean(java_predicate(self, "isFullscreen"))
        stringBuffer.append(" isProgressBarView: ")
        stringBuffer.appendboolean(java_predicate(self, "isProgressBarView"))
        stringBuffer.append(" isShowTitleBar: ")
        stringBuffer.appendboolean(java_predicate(self, "isShowTitleBar"))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.game.configuration.feature.Feature import Feature
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


def _ApplicationConfiguration_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ApplicationConfiguration, "instance", _ApplicationConfiguration_instance)


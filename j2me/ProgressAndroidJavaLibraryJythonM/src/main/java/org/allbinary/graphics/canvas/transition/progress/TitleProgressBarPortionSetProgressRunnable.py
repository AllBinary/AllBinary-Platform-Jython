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
# package org.allbinary.graphics.canvas.transition.progress

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.graphics.canvas.transition.progress.ProgressRunnable import ProgressRunnable


@java_inherited_overloads
class TitleProgressBarPortionSetProgressRunnable(ProgressRunnable):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self, midletActivity, progressCanvas):
        TitleProgressBarPortionSetProgressRunnable._java_defaults(self)
        from ab.android.app.Activity import Activity
        super(TitleProgressBarPortionSetProgressRunnable, self).__init__(midletActivity, progressCanvas)
        TitleProgressBarPortionSetProgressRunnable._init_fields(self)
    

    def run(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            progressCanvas = self.progressCanvas
            self.midletActivity.onSetProgress(int((self.progressCanvas.getValue() + java_divide(self.progressCanvas.getMaxValue(), progressCanvas.getPortion()))), self.progressCanvas.getText())
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from android.app.Activity import Activity



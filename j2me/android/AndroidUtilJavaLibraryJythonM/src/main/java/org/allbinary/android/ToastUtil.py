# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.android

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ToastUtil(object):
    instance = None
    #A member class instead of a local class using the method parameters since most of the converted languages do not have local classes.
    class MakeToast(object):

        def _init_fields(self):
            if "context" not in vars(self): self.context = None
            if "string" not in vars(self): self.string = None
            if "time" not in vars(self): self.time = 0
        

        def __init__(self, context, string, time):
            from ab.android.content.Context import Context
            ToastUtil.MakeToast._init_fields(self)
            self.context = context
            self.string = string
            self.time = time
        

        def run(self):
            from ab.android.widget.Toast import Toast
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            try:
                Toast.makeText(self.context, self.string, self.time).show()
            except Exception as e:
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        ToastUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ToastUtil.instance
    

    def makeToast(self, view, context, message, time):
        from ab.android.content.Context import Context
        from ab.android.view.View import View
        view.post(ToastUtil.MakeToast(context, message, time))
# from android.content.Context import Context
# from android.view.View import View
# from android.widget.Toast import Toast
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ToastUtil_instance():
    return ToastUtil()

lazy_static(ToastUtil, "instance", _ToastUtil_instance)


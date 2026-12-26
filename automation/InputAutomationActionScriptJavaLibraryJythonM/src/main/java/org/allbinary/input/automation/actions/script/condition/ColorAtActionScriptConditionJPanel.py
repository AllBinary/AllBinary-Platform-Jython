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
# package org.allbinary.input.automation.actions.script.condition

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class ColorAtActionScriptConditionJPanel(JPanel):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("colorAtActionScriptConditionInterface", None)
        vars(self).setdefault("blueJLabel", None)
        vars(self).setdefault("colorAtActionJButton", None)
        vars(self).setdefault("colorAtActionJDialog", None)
        vars(self).setdefault("colorAtXJTextField", None)
        vars(self).setdefault("colorAtYJTextField", None)
        vars(self).setdefault("colorRangeJLabel", None)
        vars(self).setdefault("greenJLabel", None)
        vars(self).setdefault("jLabel1", None)
        vars(self).setdefault("locationJLabel", None)
        vars(self).setdefault("maxBlueJTextField", None)
        vars(self).setdefault("maxGreenJTextField", None)
        vars(self).setdefault("maxJLabel", None)
        vars(self).setdefault("maxRedJTextField", None)
        vars(self).setdefault("minBlueJTextField", None)
        vars(self).setdefault("minGreenJTextField", None)
        vars(self).setdefault("minJLabel", None)
        vars(self).setdefault("minRedJTextField", None)
        vars(self).setdefault("okJButton", None)
        vars(self).setdefault("redJLabel", None)
        vars(self).setdefault("titleJLabel", None)
        vars(self).setdefault("xJLabel", None)
        vars(self).setdefault("yJLabel", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "colorAtActionScriptConditionInterface" not in vars(self): self.colorAtActionScriptConditionInterface = None
        if "blueJLabel" not in vars(self): self.blueJLabel = None
        if "colorAtActionJButton" not in vars(self): self.colorAtActionJButton = None
        if "colorAtActionJDialog" not in vars(self): self.colorAtActionJDialog = None
        if "colorAtXJTextField" not in vars(self): self.colorAtXJTextField = None
        if "colorAtYJTextField" not in vars(self): self.colorAtYJTextField = None
        if "colorRangeJLabel" not in vars(self): self.colorRangeJLabel = None
        if "greenJLabel" not in vars(self): self.greenJLabel = None
        if "jLabel1" not in vars(self): self.jLabel1 = None
        if "locationJLabel" not in vars(self): self.locationJLabel = None
        if "maxBlueJTextField" not in vars(self): self.maxBlueJTextField = None
        if "maxGreenJTextField" not in vars(self): self.maxGreenJTextField = None
        if "maxJLabel" not in vars(self): self.maxJLabel = None
        if "maxRedJTextField" not in vars(self): self.maxRedJTextField = None
        if "minBlueJTextField" not in vars(self): self.minBlueJTextField = None
        if "minGreenJTextField" not in vars(self): self.minGreenJTextField = None
        if "minJLabel" not in vars(self): self.minJLabel = None
        if "minRedJTextField" not in vars(self): self.minRedJTextField = None
        if "okJButton" not in vars(self): self.okJButton = None
        if "redJLabel" not in vars(self): self.redJLabel = None
        if "titleJLabel" not in vars(self): self.titleJLabel = None
        if "xJLabel" not in vars(self): self.xJLabel = None
        if "yJLabel" not in vars(self): self.yJLabel = None
    

    @java_hints(colorAtActionScriptConditionInterface="ColorAtActionScriptConditionInterface")
    def __init__(self, colorAtActionScriptConditionInterface):
        ColorAtActionScriptConditionJPanel._java_defaults(self)
        super(ColorAtActionScriptConditionJPanel, self).__init__()
        ColorAtActionScriptConditionJPanel._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.initComponents()
        self.colorAtActionScriptConditionInterface = colorAtActionScriptConditionInterface
        self.set()
    

    def set(self):
        from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
        colorRangeInterface = self.colorAtActionScriptConditionInterface.getColorRangeInterface()
        self.getMinRedJTextField().setText(java_str(colorRangeInterface.getMinRed()))
        self.getMaxRedJTextField().setText(java_str(colorRangeInterface.getMaxRed()))
        self.getMinGreenJTextField().setText(java_str(colorRangeInterface.getMinGreen()))
        self.getMaxGreenJTextField().setText(java_str(colorRangeInterface.getMaxGreen()))
        self.getMinBlueJTextField().setText(java_str(colorRangeInterface.getMinBlue()))
        self.getMaxBlueJTextField().setText(java_str(colorRangeInterface.getMaxBlue()))
        self.getColorAtXJTextField().setText(java_str(self.colorAtActionScriptConditionInterface.getPoint().x))
        self.getColorAtYJTextField().setText(java_str(self.colorAtActionScriptConditionInterface.getPoint().y))
        self.colorAtActionScriptConditionInterface.log()
    

    def update(self):
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
        colorRangeInterface = self.colorAtActionScriptConditionInterface.getColorRangeInterface()
        colorRangeInterface.setMinRed(int(int(self.getMinRedJTextField().getText())))
        colorRangeInterface.setMaxRed(int(int(self.getMaxRedJTextField().getText())))
        colorRangeInterface.setMinGreen(int(int(self.getMinGreenJTextField().getText())))
        colorRangeInterface.setMaxGreen(int(int(self.getMaxGreenJTextField().getText())))
        colorRangeInterface.setMinBlue(int(int(self.getMinBlueJTextField().getText())))
        colorRangeInterface.setMaxBlue(int(int(self.getMaxBlueJTextField().getText())))
        xString = self.getColorAtXJTextField().getText()
        if not (StringValidationUtil.getInstance().isEmpty(xString)) and StringValidationUtil.getInstance().isNumber(xString):
            setattr([_jt0 for _jt0 in (self.colorAtActionScriptConditionInterface.getPoint(),)][0], "x", java_parse_int(xString, 10))
        yString = self.getColorAtYJTextField().getText()
        if not (StringValidationUtil.getInstance().isEmpty(yString)) and StringValidationUtil.getInstance().isNumber(yString):
            setattr([_jt0 for _jt0 in (self.colorAtActionScriptConditionInterface.getPoint(),)][0], "y", java_parse_int(xString, 10))
        self.colorAtActionScriptConditionInterface.log()
    

    def getColorAtXJTextField(self):
        return self.colorAtXJTextField
    

    @java_hints(colorAtXJTextField="JTextField")
    def setColorAtXJTextField(self, colorAtXJTextField):
        self.colorAtXJTextField = colorAtXJTextField
    

    def getColorAtYJTextField(self):
        return self.colorAtYJTextField
    

    @java_hints(colorAtYJTextField="JTextField")
    def setColorAtYJTextField(self, colorAtYJTextField):
        self.colorAtYJTextField = colorAtYJTextField
    

    def getMaxBlueJTextField(self):
        return self.maxBlueJTextField
    

    @java_hints(maxBlueJTextField="JTextField")
    def setMaxBlueJTextField(self, maxBlueJTextField):
        self.maxBlueJTextField = maxBlueJTextField
    

    def getMaxGreenJTextField(self):
        return self.maxGreenJTextField
    

    @java_hints(maxGreenJTextField="JTextField")
    def setMaxGreenJTextField(self, maxGreenJTextField):
        self.maxGreenJTextField = maxGreenJTextField
    

    def getMaxRedJTextField(self):
        return self.maxRedJTextField
    

    @java_hints(maxRedJTextField="JTextField")
    def setMaxRedJTextField(self, maxRedJTextField):
        self.maxRedJTextField = maxRedJTextField
    

    def getMinBlueJTextField(self):
        return self.minBlueJTextField
    

    @java_hints(minBlueJTextField="JTextField")
    def setMinBlueJTextField(self, minBlueJTextField):
        self.minBlueJTextField = minBlueJTextField
    

    def getMinGreenJTextField(self):
        return self.minGreenJTextField
    

    @java_hints(minGreenJTextField="JTextField")
    def setMinGreenJTextField(self, minGreenJTextField):
        self.minGreenJTextField = minGreenJTextField
    

    def getMinRedJTextField(self):
        return self.minRedJTextField
    

    @java_hints(minRedJTextField="JTextField")
    def setMinRedJTextField(self, minRedJTextField):
        self.minRedJTextField = minRedJTextField
    

    def getYJLabel(self):
        return self.yJLabel
    

    @java_hints(yJLabel="JLabel")
    def setYJLabel(self, yJLabel):
        self.yJLabel = yJLabel
    

    def getColorAtActionJDialog(self):
        return self.colorAtActionJDialog
    

    @java_hints(colorAtActionJDialog="JDialog")
    def setColorAtActionJDialog(self, colorAtActionJDialog):
        self.colorAtActionJDialog = colorAtActionJDialog
    

    def initComponents(self):
        self.colorAtActionJDialog = JDialog()
        self.titleJLabel = JLabel()
        self.locationJLabel = JLabel()
        self.colorAtXJTextField = JTextField()
        self.xJLabel = JLabel()
        self.yJLabel = JLabel()
        self.colorAtYJTextField = JTextField()
        self.colorRangeJLabel = JLabel()
        self.redJLabel = JLabel()
        self.minJLabel = JLabel()
        self.maxJLabel = JLabel()
        self.greenJLabel = JLabel()
        self.blueJLabel = JLabel()
        self.minRedJTextField = JTextField()
        self.maxRedJTextField = JTextField()
        self.maxGreenJTextField = JTextField()
        self.minBlueJTextField = JTextField()
        self.maxBlueJTextField = JTextField()
        self.okJButton = JButton()
        self.minGreenJTextField = JTextField()
        self.colorAtActionJButton = JButton()
        self.jLabel1 = JLabel()
        self.colorAtActionJDialog.setMinimumSize(Dimension(350, 250))
        self.titleJLabel.setText("              Color At Action Options            ")
        self.locationJLabel.setText("Location:")
        self.xJLabel.setText("X:")
        self.yJLabel.setText("Y:")
        self.colorRangeJLabel.setText("Color Range")
        self.redJLabel.setText("Red:")
        self.minJLabel.setText("Minimum")
        self.maxJLabel.setText("Maximum")
        self.greenJLabel.setText("Green:")
        self.blueJLabel.setText("Blue:")
        self.okJButton.setText("OK")
        _java_listener_owner = self
        class _JavaListenerN70055(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "okJButtonActionPerformed") else _java_listener_owner).okJButtonActionPerformed(evt)
        self.okJButton.addActionListener(_JavaListenerN70055()
            )
        colorAtActionJDialogLayout = GroupLayout(self.colorAtActionJDialog.getContentPane())
        self.colorAtActionJDialog.getContentPane().setLayout(colorAtActionJDialogLayout)
        colorAtActionJDialogLayout.setHorizontalGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addContainerGap().addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.TRAILING).addComponent(self.okJButton).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING, False).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.blueJLabel).addComponent(self.greenJLabel).addComponent(self.redJLabel).addComponent(self.colorRangeJLabel)).addGap(29, 29, 29)).addGroup(GroupLayout.Alignment.TRAILING, colorAtActionJDialogLayout.createSequentialGroup().addComponent(self.locationJLabel).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, GroupLayout.DEFAULT_SIZE, 32767).addComponent(self.xJLabel).addGap(18, 18, 18))).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.minBlueJTextField, GroupLayout.DEFAULT_SIZE, 40, 32767).addComponent(self.minGreenJTextField, GroupLayout.DEFAULT_SIZE, 40, 32767).addComponent(self.minJLabel, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addComponent(self.minRedJTextField, GroupLayout.DEFAULT_SIZE, 40, 32767).addComponent(self.colorAtXJTextField, GroupLayout.DEFAULT_SIZE, 40, 32767)).addGap(16, 16, 16))).addGap(6, 6, 6).addComponent(self.yJLabel).addGap(24, 24, 24).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.TRAILING).addComponent(self.maxJLabel, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addGroup(GroupLayout.Alignment.LEADING, colorAtActionJDialogLayout.createSequentialGroup().addGap(1, 1, 1).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING, False).addComponent(self.maxBlueJTextField, GroupLayout.Alignment.TRAILING).addComponent(self.maxRedJTextField, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, 43, 32767).addComponent(self.maxGreenJTextField, GroupLayout.Alignment.TRAILING, GroupLayout.PREFERRED_SIZE, 43, GroupLayout.PREFERRED_SIZE))).addComponent(self.colorAtYJTextField, GroupLayout.Alignment.LEADING, GroupLayout.DEFAULT_SIZE, 44, 32767)).addGap(22, 22, 22)).addGroup(GroupLayout.Alignment.TRAILING, colorAtActionJDialogLayout.createSequentialGroup().addComponent(self.titleJLabel).addGap(33, 33, 33)))))
        colorAtActionJDialogLayout.setVerticalGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addContainerGap().addComponent(self.titleJLabel).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addGap(15, 15, 15).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.xJLabel).addComponent(self.locationJLabel).addComponent(self.colorAtXJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addComponent(self.yJLabel)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.minJLabel).addComponent(self.colorRangeJLabel)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.minRedJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addComponent(self.redJLabel)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.greenJLabel).addComponent(self.minGreenJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(colorAtActionJDialogLayout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.blueJLabel).addComponent(self.minBlueJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, 17, 32767).addComponent(self.okJButton)).addGroup(colorAtActionJDialogLayout.createSequentialGroup().addGap(14, 14, 14).addComponent(self.colorAtYJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.maxJLabel).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.maxRedJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.maxGreenJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.maxBlueJTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE))).addContainerGap()))
        self.setPreferredSize(Dimension(100, 0))
        self.colorAtActionJButton.setText("Edit")
        _java_listener_owner = self
        class _JavaListenerN73808(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "colorAtActionJButtonActionPerformed") else _java_listener_owner).colorAtActionJButtonActionPerformed(evt)
        self.colorAtActionJButton.addActionListener(_JavaListenerN73808()
            )
        self.jLabel1.setText("Color At:")
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jLabel1).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED, 15, 32767).addComponent(self.colorAtActionJButton)))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel1).addComponent(self.colorAtActionJButton)))
    

    @java_hints(evt="ActionEvent")
    def okJButtonActionPerformed(self, evt):
        self.update()
        self.getColorAtActionJDialog().setVisible(False)
    

    @java_hints(evt="ActionEvent")
    def colorAtActionJButtonActionPerformed(self, evt):
        self.getColorAtActionJDialog().setVisible(True)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.Dimension import Dimension
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JDialog import JDialog
# from javax.swing.JLabel import JLabel
# from javax.swing.JTextField import JTextField
# from javax.swing.LayoutStyle import LayoutStyle



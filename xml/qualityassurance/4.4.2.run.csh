#! /bin/csh -f
#*********************************************************************
#                                                     21 December 2012
#               Andrew J. Worth
#               andy@neuromorphometrics.com
#
#               Neuromorphometrics
#               22 Westminster Street
#               Somerville, MA  02144-1630  USA
#
#               http://neuromorphometrics.com
#
#*********************************************************************
#*                                                                   *
#*  (c) Copyright 2012 Neuromorphometrics      All rights reserved   *
#*                                                                   *
#*********************************************************************

# run this file from the main project directory

set NVM = ~/Development/src/NVM-osx/nvm.app/Contents/MacOS/nvm

#setenv MallocScribble yes
#setenv MallocPreScribble yes
#setenv MallocGuardEdges yes
#setenv MallocStackLogging yes
#setenv MallocStackLoggingNoCompact yes
#setenv MallocErrorAbort yes

set HERE = `pwd`
echo HERE is $HERE
set ME = $HERE/$0
echo ME is $ME

set DATE = `date '+%y%m%d%H%M%S'`

set SMPATH     = "xml/qualityassurance"
set TARDIRNAME = "Archive/tars_before_4.4.2.run.csh"
set NOTESTAIL  = "Notations.xml"

set S1NUM = "4.4.2.e1"
set S2NUM = "4.4.2.e2"
set S3NUM = "4.4.2.e3"
set S4NUM = "4.4.2.e4"

# Make sure tar directory exists
if ( ! -e $TARDIRNAME ) then
  echo mkdir -p $TARDIRNAME
  mkdir -p $TARDIRNAME
endif

# Check for recovery command line argument
set RECOVER = "no"
if ( "$1" == "-r" ) then
  set RECOVER = "yes"
endif

#source completeScanList

# Final Deliverable: All 63 scans
set DATA = ( \
1000 3 glm \
1001 3 glm \
1002 3 glm \
1004 3 glm \
1005 3 glm \
1006 3 glm \
1007 3 glm \
1008 3 glm \
1009 3 glm \
1010 3 glm \
1011 3 glm \
1012 3 glm \
1013 3 glm \
1014 3 glm \
1015 3 glm \
1017 3 glm \
1018 3 glm \
1019 3 glm \
1023 3 glm \
1036 3 glm \
1101 3 glm \
1104 3 glm \
1107 3 glm \
1110 3 glm \
1113 3 glm \
1116 3 glm \
1119 3 glm \
1122 3 glm \
1125 3 glm \
1128 3 glm \
1102 3 glm \
1105 3 glm \
1108 3 glm \
1111 3 glm \
1114 3 glm \
1117 3 glm \
1120 3 glm \
1123 3 glm \
1126 3 glm \
1129 3 glm \
1103 3 glm \
1106 3 glm \
1109 3 glm \
1112 3 glm \
1115 3 glm \
1118 3 glm \
1121 3 glm \
1124 3 glm \
1127 3 glm \
1130 3 glm \
1131 1 glm \
1132 1 glm \
1133 1 glm \
1134 1 glm \
1135 1 glm \
1136 1 glm \
1137 1 glm \
1138 1 glm \
1139 1 glm \
1140 1 glm \
1141 1 glm \
1142 1 glm \
1143 1 glm \
)

while ( $#DATA != 0 )

  set PID  = $DATA[1]
  set SCN  = $DATA[2]
  set SEG  = $DATA[3]
  echo Now doing: $PID $SCN $SEG

  set OTLPATH    = "Data/$PID/$SCN/otl"
  set FIRSTTFILE = "$TARDIRNAME/First-${PID}_${SCN}_${SEG}_otl.tgz"
  set TFILE      = "$TARDIRNAME/${PID}_${SCN}_${SEG}_otl.tgz"
  set LOG        = "$TARDIRNAME/${PID}_${SCN}_${SEG}.txt"
  set NOTESTAR   = "$TARDIRNAME/${PID}_${SCN}_${SEG}_${NOTESTAIL}.tgz"

  # Make sure the log file doesn't exist already because we're
  # appending to it (save the old one if re-doing)
  if ( -e $LOG ) then
    mv $LOG $LOG.$DATE
  endif

  # Make sure recovery tar file exists, this will never be deleted
  if ( ! -e $FIRSTTFILE ) then
    echo tar zcf $FIRSTTFILE $OTLPATH
    tar zcf $FIRSTTFILE $OTLPATH
  else
    echo 
  endif
  # Recovery using first tar file
  if ( "$RECOVER" == "yes" ) then
    echo rm -rf $OTLPATH
    rm -rf $OTLPATH
    echo tar zxf $FIRSTTFILE $OTLPATH
    tar zxf $FIRSTTFILE $OTLPATH
  endif

  # Save a backup copy of the CURRENT outlines just before running
  if ( -e $TFILE ) then
    echo mv $TFILE $TFILE.$DATE
    mv $TFILE $TFILE.$DATE
  endif
  echo tar zcf $TFILE $OTLPATH
  tar zcf $TFILE $OTLPATH

  echo " "
  echo " Saving any current note files"
  echo "------------------------------------------------------------"
  if ( -e $OTLPATH/${SEG}_Notations.${S1NUM}.xml ) then
    echo mv $OTLPATH/${SEG}_Notations.${S1NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S1NUM}.$DATE.xml >>& $LOG
    mv $OTLPATH/${SEG}_Notations.${S1NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S1NUM}.$DATE.xml 
  endif

  if ( -e $OTLPATH/${SEG}_Notations.${S2NUM}.xml ) then
    echo mv $OTLPATH/${SEG}_Notations.${S2NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S2NUM}.$DATE.xml >>& $LOG
    mv $OTLPATH/${SEG}_Notations.${S2NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S2NUM}.$DATE.xml 
  endif

  if ( -e $OTLPATH/${SEG}_Notations.${S3NUM}.xml ) then
    echo mv $OTLPATH/${SEG}_Notations.${S3NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S3NUM}.$DATE.xml >>& $LOG
    mv $OTLPATH/${SEG}_Notations.${S3NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S3NUM}.$DATE.xml 
  endif

  if ( -e $OTLPATH/${SEG}_Notations.${S4NUM}.xml ) then
    echo mv $OTLPATH/${SEG}_Notations.${S4NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S4NUM}.$DATE.xml >>& $LOG
    mv $OTLPATH/${SEG}_Notations.${S4NUM}.xml \
       $OTLPATH/${SEG}_Notations.${S4NUM}.$DATE.xml 
  endif

  echo " "
  echo " Check for regions of Right Cerebral Exterior and save Notes"
  echo "------------------------------------------------------------"
  set SFILE = "$SMPATH/${S1NUM}.CheckRightCerebCortex.xml"
  # Run nvm
  echo nvm -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
  $NVM -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
 

  echo " "
  echo " Check for regions of Left Cerebral Exterior and save Notes"
  echo "------------------------------------------------------------"
  set SFILE = "$SMPATH/${S2NUM}.CheckLeftCerebCortex.xml"
  # Run nvm
  echo nvm -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
  $NVM -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
 
  echo " "
  echo " Fix regions of Right Cerebral Exterior and save Notes"
  echo "------------------------------------------------------------"
  set SFILE = "$SMPATH/${S3NUM}.FixRightCerebCortex.xml"
  # Run nvm
  echo nvm -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
  $NVM -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
 
  echo " "
  echo " Fix regions of Left Cerebral Exterior and save Notes"
  echo "------------------------------------------------------------"
  set SFILE = "$SMPATH/${S4NUM}.FixLeftCerebCortex.xml"
  # Run nvm
  echo nvm -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
  $NVM -v -noUI -noReRun -loadScript $SFILE $PID $SCN >>& $LOG
 

  echo " "
  echo " Tar myself, Notations files and SegMentor scripts"
  echo "------------------------------------------------------------"
  if ( -e $NOTESTAR ) then
    mv $NOTESTAR $NOTESTAR.$DATE
  endif
  tar zcf $NOTESTAR $ME \
          $OTLPATH/${SEG}_Notations.${S1NUM}.xml \
          $OTLPATH/${SEG}_Notations.${S2NUM}.xml \
          $OTLPATH/${SEG}_Notations.${S3NUM}.xml \
          $OTLPATH/${SEG}_Notations.${S4NUM}.xml \
          "SegMentor/$SMPATH/${S1NUM}.CheckRightCerebCortex.xml"\
          "SegMentor/$SMPATH/${S2NUM}.CheckLeftCerebCortex.xml"\
          "SegMentor/$SMPATH/${S3NUM}.FixRightCerebCortex.xml"\
          "SegMentor/$SMPATH/${S4NUM}.FixLeftCerebCortex.xml"


  shift DATA
  shift DATA
  shift DATA

#       echo PRESS RETURN TO CONTINUE
#       echo $<
end

echo " "
echo " "
echo "------------------------------------------------------------"
echo " Summary for each scan"
echo "------------------------------------------------------------"
echo " "
echo "The outline files have been corrected to remove small"
echo "  regions of exterior"
echo " "
echo "There are two Notation files that still has things to fix:"
echo "in them by hand:"
echo "  glm_Notations.4.4.2.a.xml - Right side exterior"
echo "  glm_Notations.4.4.2.b.xml - Left  side exterior"
echo " "
echo "The other two Notation files are temporary save files:"
echo "  glm_Notations.4.4.1.a.xml"
echo "  glm_Notations.4.4.1.b.xml"
echo " "
echo "The idea here was to chop up processing into smaller"
echo "chunks so NVM wouldn't barf!  This was done two ways."
echo "First, right and left cerebral exterior were done"
echo "separately, and second, finding problems was separated"
echo "from fixing them."
echo " "
